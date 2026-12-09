"""Chatterbox Multilingual (cb_charon_canli) + Faster-Whisper word-level aligner
for the Nasıl Yapıldı (NY) @so.thats.how 3D cutaway series.

Usage:
    python video/sth/cb_synth.py video/sth/scripts/NY_STH_01_KILIT.json video/sth/ses/NY_STH_01_KILIT
"""
import difflib
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel

SR_OUT = 44100
REF_MP3 = "sunucu/ses_atolyesi/tohum/gm_charon.mp3"


def norm_word(w: str) -> str:
    tr_map = str.maketrans("ÇĞİÖŞÜçğıöşü", "cgiosucgiosu")
    return re.sub(r"[^a-z0-9]", "", w.translate(tr_map).lower())


def split_sentences(text: str) -> list[str]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]
    return parts if parts else [text.strip()]


def decode_to_mono_44k(path: Path) -> np.ndarray:
    cmd = [
        "ffmpeg", "-v", "error", "-y", "-i", str(path),
        "-f", "f32le", "-acodec", "pcm_f32le",
        "-ac", "1", "-ar", str(SR_OUT), "pipe:1",
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, check=True)
    return np.frombuffer(res.stdout, dtype=np.float32).copy()


def align_script_words(script_text: str, whisper_words: list[dict], seg_dur: float) -> list[dict]:
    """Map exact Turkish script words (preserving punctuation & diacritics) to Whisper timestamps."""
    tokens = [t for t in script_text.strip().split() if t]
    if not tokens:
        return []
    n_tok = len(tokens)
    if not whisper_words:
        # Proportional fallback
        step = seg_dur / n_tok
        return [
            {"text": tok, "start": round(i * step, 3), "end": round((i + 1) * step, 3)}
            for i, tok in enumerate(tokens)
        ]

    s_norm = [norm_word(t) for t in tokens]
    w_norm = [norm_word(w["text"]) for w in whisper_words]
    sm = difflib.SequenceMatcher(None, s_norm, w_norm)

    mapped = [None] * n_tok
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                ww = whisper_words[j1 + k]
                mapped[i1 + k] = (ww["start"], ww["end"])
        elif tag == "replace":
            # Distribute Whisper span across replaced script tokens
            span_s = whisper_words[j1]["start"]
            span_e = whisper_words[j2 - 1]["end"]
            cnt = i2 - i1
            dt = max(0.05, span_e - span_s) / cnt
            for k in range(cnt):
                mapped[i1 + k] = (span_s + k * dt, span_s + (k + 1) * dt)

    # Interpolate any remaining unmapped (deleted) tokens cleanly between neighbors
    for i in range(n_tok):
        if mapped[i] is not None:
            continue
        # Find nearest previous and next mapped
        prev_end = 0.0
        for p in range(i - 1, -1, -1):
            if mapped[p] is not None:
                prev_end = mapped[p][1]
                break
        next_idx = n_tok
        next_start = seg_dur
        for q in range(i + 1, n_tok):
            if mapped[q] is not None:
                next_idx = q
                next_start = mapped[q][0]
                break
        gap_cnt = next_idx - i
        dt = max(0.04, next_start - prev_end) / gap_cnt
        for k in range(gap_cnt):
            mapped[i + k] = (prev_end + k * dt, prev_end + (k + 1) * dt)

    out = []
    for tok, (st, en) in zip(tokens, mapped):
        st = max(0.0, min(seg_dur - 0.03, st))
        en = max(st + 0.04, min(seg_dur, en))
        out.append({"text": tok, "start": round(st, 3), "end": round(en, 3)})
    return out


def group_words_into_lines(words: list[dict], max_words: int = 4, max_chars: int = 24) -> list[dict]:
    lines = []
    cur = []
    cur_chars = 0
    for w in words:
        wlen = len(w["text"])
        ends_sent = cur and cur[-1]["text"].endswith((".", "?", "!", ":", ","))
        if cur and (len(cur) >= max_words or cur_chars + wlen + 1 > max_chars or ends_sent):
            lines.append(cur)
            cur = []
            cur_chars = 0
        cur.append(w)
        cur_chars += wlen + 1
    if cur:
        lines.append(cur)
    result = []
    for ln in lines:
        result.append({
            "start": round(ln[0]["start"], 3),
            "end": round(ln[-1]["end"], 3),
            "pill": ln[0]["pill"],
            "words": [
                {"text": w["text"], "start": round(w["start"], 3), "end": round(w["end"], 3)}
                for w in ln
            ],
        })
    return result


def main():
    script_path = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(script_path.read_text(encoding="utf-8"))

    ref_wav = Path("/tmp/cb_charon_ref.wav")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", REF_MP3, "-ar", "24000", "-ac", "1", str(ref_wav)],
        check=True,
    )

    torch.set_num_threads(os.cpu_count() or 4)
    t0 = time.time()
    print("NOT: Chatterbox Multilingual yukleniyor...", flush=True)
    model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    sr_cb = model.sr
    print(f"NOT: Chatterbox hazir ({time.time() - t0:.1f} sn, sr={sr_cb})", flush=True)

    print("NOT: Faster-Whisper (small) yukleniyor...", flush=True)
    whisper = WhisperModel("small", device="cpu", compute_type="int8")

    # cb_charon_canli settings from kutuphane.json
    exag_hook = float(cfg.get("cb_exaggeration_hook", 0.72))
    cfg_hook = float(cfg.get("cb_cfg_hook", 0.30))
    exag_body = float(cfg.get("cb_exaggeration_body", 0.65))
    cfg_body = float(cfg.get("cb_cfg_body", 0.34))
    speed = float(cfg.get("cb_speed", 1.05))

    lead_in = 0.22
    cursor = lead_in
    seg_pcms = []
    timeline_segments = []
    all_words = []

    for idx, seg in enumerate(cfg["segments"]):
        t_seg = time.time()
        sentences = split_sentences(seg["text"])
        is_hook = seg.get("pill") == "orange" or idx < 2
        exag = exag_hook if is_hook else exag_body
        cfg_w = cfg_hook if is_hook else cfg_body

        sent_wavs = []
        sent_pause = np.zeros(int(sr_cb * 0.16), dtype=np.float32)
        for s_i, sent in enumerate(sentences):
            torch.manual_seed(1234 + idx * 17 + s_i)
            with torch.inference_mode():
                wav = model.generate(
                    sent,
                    language_id="tr",
                    audio_prompt_path=str(ref_wav),
                    exaggeration=exag,
                    cfg_weight=cfg_w,
                )
            arr = wav.squeeze(0).cpu().numpy().astype(np.float32)
            # Trim excess leading/trailing silence inside each generated sentence
            nz = np.where(np.abs(arr) > 0.008)[0]
            if len(nz) > 0:
                a0 = max(0, int(nz[0]) - int(0.03 * sr_cb))
                a1 = min(len(arr), int(nz[-1]) + int(0.08 * sr_cb))
                arr = arr[a0:a1]
            sent_wavs.append(arr)
            if s_i < len(sentences) - 1:
                sent_wavs.append(sent_pause)

        raw_seg = np.concatenate(sent_wavs) if sent_wavs else np.zeros(sr_cb, dtype=np.float32)
        tmp_raw = Path(f"/tmp/seg_{idx:02d}_raw.wav")
        tmp_clean = Path(f"/tmp/seg_{idx:02d}_clean.wav")
        sf.write(str(tmp_raw), raw_seg, sr_cb)

        # Speed adjust + broadcast loudnorm (-16 LUFS)
        af = (f"atempo={speed:.3f}," if abs(speed - 1.0) > 0.01 else "") + "loudnorm=I=-16:TP=-1.5:LRA=11"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(tmp_raw), "-af", af, "-ar", str(SR_OUT), "-ac", "1", str(tmp_clean)],
            check=True,
        )

        pcm = decode_to_mono_44k(tmp_clean)
        dur = len(pcm) / SR_OUT

        # Faster-Whisper word-level alignment on clean segment WAV
        w_segs, _ = whisper.transcribe(str(tmp_clean), language="tr", word_timestamps=True)
        w_words = [
            {"text": x.word.strip(), "start": float(x.start), "end": float(x.end)}
            for sg in w_segs
            for x in (sg.words or [])
            if x.word.strip()
        ]
        aligned = align_script_words(seg["text"], w_words, dur)

        seg_start = cursor
        seg_end = cursor + dur
        for w in aligned:
            all_words.append({
                "text": w["text"],
                "start": round(seg_start + w["start"], 3),
                "end": round(seg_start + w["end"], 3),
                "pill": seg.get("pill", "blue"),
                "seg_id": seg["id"],
            })

        seg_pcms.append((seg_start, pcm))
        timeline_segments.append({
            "id": seg["id"],
            "start": round(seg_start, 3),
            "end": round(seg_end, 3),
            "duration": round(dur, 3),
            "pill": seg.get("pill", "blue"),
            "text": seg["text"],
            "sfx": seg.get("sfx", []),
        })
        cursor = seg_end + float(seg.get("pause_after", 0.25))
        print(f"NOT: [{idx+1:02d}/{len(cfg['segments']):02d}] {seg['id']} ({dur:.2f}s ses, {time.time()-t_seg:.1f}s cpu)", flush=True)

    total_duration = round(cursor + float(cfg.get("outro_hold", 2.4)), 3)
    total_samples = int(math.ceil(total_duration * SR_OUT))
    voice_buf = np.zeros(total_samples, dtype=np.float32)

    for seg_start, pcm in seg_pcms:
        i0 = int(seg_start * SR_OUT)
        i1 = min(total_samples, i0 + len(pcm))
        ln = i1 - i0
        if ln > 0:
            voice_buf[i0:i1] += pcm[:ln]

    voice_wav = out_dir / "_voice_master.wav"
    voice_mp3 = out_dir / "voice_master.mp3"
    sf.write(str(voice_wav), np.clip(voice_buf, -0.98, 0.98), SR_OUT)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(voice_wav), "-ar", "44100", "-ac", "1", "-b:a", "192k", str(voice_mp3)],
        check=True,
    )
    voice_wav.unlink(missing_ok=True)

    # Group captions cleanly per segment
    caption_lines = []
    by_seg = {}
    for w in all_words:
        by_seg.setdefault(w["seg_id"], []).append(w)
    for seg in timeline_segments:
        caption_lines.extend(group_words_into_lines(by_seg.get(seg["id"], []), max_words=4, max_chars=24))
    for i in range(len(caption_lines)):
        if i + 1 < len(caption_lines):
            gap = caption_lines[i + 1]["start"] - caption_lines[i]["end"]
            if 0 < gap <= 0.25:
                caption_lines[i]["end"] = caption_lines[i + 1]["start"]
        else:
            caption_lines[i]["end"] = round(caption_lines[i]["end"] + 0.20, 3)

    timeline = {
        "kod": cfg.get("kod", script_path.stem),
        "voice_engine": "chatterbox_multilingual",
        "voice_id": "cb_charon_canli",
        "title": cfg["title"],
        "eyebrow": cfg["eyebrow"],
        "subtitle": cfg["subtitle"],
        "total_duration": total_duration,
        "outro_start": round(timeline_segments[-1]["end"] - 0.10, 3),
        "segments": timeline_segments,
        "captions": caption_lines,
    }
    (out_dir / "chatterbox_timeline.json").write_text(
        json.dumps(timeline, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"NOT: TAMAM {timeline['kod']} · {total_duration:.2f}s · {len(caption_lines)} altyazi satiri", flush=True)


if __name__ == "__main__":
    main()
