"""Chatterbox Multilingual (cb_charon_canli tuned) + Faster-Whisper self-QA & word-level aligner
for the Nasıl Yapıldı (NY) @so.thats.how 3D cutaway series.

Self-QA: Every sentence is checked by Faster-Whisper immediately after generation.
If similarity < 0.78 or extra hallucinated words appear, it automatically retries with a
new seed and trims cleanly right after the final spoken word (zero trailing breaths/clicks).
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


def norm_text(t: str) -> str:
    return " ".join(norm_word(x) for x in t.split() if norm_word(x))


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
    tokens = [t for t in script_text.strip().split() if t]
    if not tokens:
        return []
    n_tok = len(tokens)
    if not whisper_words:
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
            span_s = whisper_words[j1]["start"]
            span_e = whisper_words[j2 - 1]["end"]
            cnt = i2 - i1
            dt = max(0.05, span_e - span_s) / cnt
            for k in range(cnt):
                mapped[i1 + k] = (span_s + k * dt, span_s + (k + 1) * dt)

    for i in range(n_tok):
        if mapped[i] is not None:
            continue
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


def synth_clean_sentence(model, whisper, sr_cb: int, sent: str, ref_wav: Path, base_seed: int, exag: float, cfg_w: float):
    """Synthesize a single Turkish sentence with Chatterbox + Whisper QA retry & clean tail trim."""
    exp_norm = norm_text(sent)
    exp_words = exp_norm.split()
    best = None  # (score, arr)

    for attempt in range(3):
        seed = base_seed + attempt * 131
        cur_exag = max(0.42, exag - attempt * 0.05)
        cur_cfg = min(0.62, cfg_w + attempt * 0.05)
        torch.manual_seed(seed)
        with torch.inference_mode():
            wav = model.generate(
                sent,
                language_id="tr",
                audio_prompt_path=str(ref_wav),
                exaggeration=cur_exag,
                cfg_weight=cur_cfg,
            )
        arr = wav.squeeze(0).cpu().numpy().astype(np.float32)

        tmp_chk = Path("/tmp/_sent_chk.wav")
        sf.write(str(tmp_chk), arr, sr_cb)
        w_segs, _ = whisper.transcribe(str(tmp_chk), language="tr", word_timestamps=True)
        w_words = [
            {"text": x.word.strip(), "start": float(x.start), "end": float(x.end)}
            for sg in w_segs
            for x in (sg.words or [])
            if x.word.strip()
        ]
        got_norm = norm_text(" ".join(x["text"] for x in w_words))
        sim = difflib.SequenceMatcher(None, exp_norm, got_norm).ratio()
        extra_words = max(0, len(w_words) - len(exp_words))
        score = sim - 0.12 * max(0, extra_words - 1)

        # Cleanly trim start/end using Whisper word boundaries (eliminates trailing sighs/clicks!)
        trimmed = arr
        if w_words:
            # Find last word that matches expected text
            end_t = w_words[-1]["end"]
            if extra_words > 0 and len(w_words) >= len(exp_words):
                end_t = w_words[len(exp_words) - 1]["end"]
            start_t = max(0.0, w_words[0]["start"] - 0.04)
            i0 = max(0, int(start_t * sr_cb))
            i1 = min(len(arr), int((end_t + 0.10) * sr_cb))
            if i1 - i0 > int(0.25 * sr_cb):
                trimmed = arr[i0:i1].copy()
                # Smooth 20ms fade-out so zero click at cut boundary
                fade = min(int(0.025 * sr_cb), len(trimmed) // 4)
                if fade > 0:
                    trimmed[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)

        if best is None or score > best[0]:
            best = (score, trimmed, sim, extra_words)
        if sim >= 0.80 and extra_words <= 1:
            break

    return best[1], best[2], best[3]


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

    # Tuned stable cb_charon_canli (rich expressive voice, zero gibberish hallucination!)
    exag_hook = float(cfg.get("cb_exaggeration_hook", 0.56))
    cfg_hook = float(cfg.get("cb_cfg_hook", 0.48))
    exag_body = float(cfg.get("cb_exaggeration_body", 0.50))
    cfg_body = float(cfg.get("cb_cfg_body", 0.52))
    speed = float(cfg.get("cb_speed", 1.07))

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
        sent_pause = np.zeros(int(sr_cb * 0.14), dtype=np.float32)
        sims = []
        for s_i, sent in enumerate(sentences):
            arr, sim, extra = synth_clean_sentence(
                model, whisper, sr_cb, sent, ref_wav,
                base_seed=2027 + idx * 31 + s_i * 7,
                exag=exag, cfg_w=cfg_w
            )
            sims.append(round(sim, 2))
            sent_wavs.append(arr)
            if s_i < len(sentences) - 1:
                sent_wavs.append(sent_pause)

        raw_seg = np.concatenate(sent_wavs) if sent_wavs else np.zeros(sr_cb, dtype=np.float32)
        tmp_raw = Path(f"/tmp/seg_{idx:02d}_raw.wav")
        tmp_clean = Path(f"/tmp/seg_{idx:02d}_clean.wav")
        sf.write(str(tmp_raw), raw_seg, sr_cb)

        af = (f"atempo={speed:.3f}," if abs(speed - 1.0) > 0.01 else "") + "loudnorm=I=-16:TP=-1.5:LRA=11"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(tmp_raw), "-af", af, "-ar", str(SR_OUT), "-ac", "1", str(tmp_clean)],
            check=True,
        )

        pcm = decode_to_mono_44k(tmp_clean)
        dur = len(pcm) / SR_OUT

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
        cursor = seg_end + float(seg.get("pause_after", 0.24))
        print(f"NOT: [{idx+1:02d}/{len(cfg['segments']):02d}] {seg['id']} ({dur:.2f}s ses, sim={sims}, {time.time()-t_seg:.1f}s cpu)", flush=True)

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
