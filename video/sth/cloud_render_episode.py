"""Self-contained Cloud / Local 3D Video Renderer for 'Aslında Nasıl Çalışır?' (STH).

Inputs:
  --script   Path to episode script JSON (e.g. video/sth/scripts/NY_STH_02_KALEM.json)
  --ses-dir  Path to Chatterbox output dir containing voice_master.mp3 + chatterbox_timeline.json
  --engine   Path to engine directory containing scene_universal.html, three.min.js, builders_*.js
  --out-dir  Output directory where <KOD>.mp4, <KOD>.jpg, and <KOD>.json are written
  --fps      Framerate (default: 25; clean 1080x1920 H.264)
"""
import argparse
import functools
import http.server
import json
import math
import socketserver
import subprocess
import sys
import threading
import time
import wave
from pathlib import Path

import numpy as np
from playwright.sync_api import sync_playwright

SR = 44100


# =============================================================================
# 1. PROCEDURAL MECHANICAL FOLEY & WARM AMBIENT BED (CC0 SELF-CONTAINED)
# =============================================================================
def bandpass_noise(n: int, f_low: float, f_high: float, seed: int = 1) -> np.ndarray:
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal(n).astype(np.float32)
    spec = np.fft.rfft(noise)
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    mask = ((freqs >= f_low) & (freqs <= f_high)).astype(np.float32)
    out = np.fft.irfft(spec * mask, n=n).astype(np.float32)
    mx = float(np.max(np.abs(out))) + 1e-6
    return out / mx


def make_sfx(kind: str, pitch_step: int = 0) -> np.ndarray:
    if kind == "whoosh_slice":
        dur = 0.55
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        air = bandpass_noise(n, 350, 3200, seed=11) * np.sin(np.pi * t / dur) ** 1.4
        sub = np.sin(2 * np.pi * (140 * np.exp(-t * 4.5)) * t) * np.exp(-t * 6.0)
        return (0.55 * air + 0.45 * sub).astype(np.float32)

    if kind == "air_lift":
        dur = 0.65
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        air = bandpass_noise(n, 400, 2600, seed=12) * (t / dur) * np.exp(-((t - 0.35) / 0.22) ** 2)
        sweep = np.sin(2 * np.pi * (160 + 220 * (t / dur)) * t) * np.sin(np.pi * t / dur) * 0.22
        return (0.6 * air + sweep).astype(np.float32)

    if kind == "pop_badge":
        dur = 0.14
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        f = 520 + 380 * np.exp(-t * 38.0)
        return (0.8 * np.sin(2 * np.pi * f * t) * np.exp(-t * 34.0)).astype(np.float32)

    if kind == "spring_ping":
        dur = 0.45
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        f0 = 620.0
        vib = 1.0 + 0.045 * np.sin(2 * np.pi * 24.0 * t) * np.exp(-t * 4.0)
        s = (
            0.55 * np.sin(2 * np.pi * f0 * vib * t)
            + 0.30 * np.sin(2 * np.pi * f0 * 2.13 * vib * t)
            + 0.15 * np.sin(2 * np.pi * f0 * 3.41 * t)
        ) * np.exp(-t * 8.5)
        return s.astype(np.float32)

    if kind == "snap_clack":
        dur = 0.28
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        transient = bandpass_noise(n, 1400, 6500, seed=19) * np.exp(-t * 70.0)
        metal = (0.5 * np.sin(2 * np.pi * 1180 * t) + 0.35 * np.sin(2 * np.pi * 2420 * t)) * np.exp(-t * 28.0)
        thump = np.sin(2 * np.pi * (115 * np.exp(-t * 14.0)) * t) * np.exp(-t * 18.0)
        return (0.55 * transient + 0.45 * metal + 0.60 * thump).astype(np.float32)

    if kind == "laser_hum":
        dur = 0.85
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        env = np.sin(np.pi * t / dur) ** 1.2
        s = (
            0.5 * np.sin(2 * np.pi * 330 * t)
            + 0.3 * np.sin(2 * np.pi * 660 * t)
            + 0.2 * np.sin(2 * np.pi * 990 * t)
        ) * env * 0.45
        return s.astype(np.float32)

    if kind == "key_jingle":
        dur = 0.40
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        s = np.zeros(n, dtype=np.float32)
        for off, freq in [(0.0, 2950), (0.06, 3680), (0.12, 4320)]:
            i0 = int(off * SR)
            tt = t[: n - i0]
            s[i0:] += 0.35 * np.sin(2 * np.pi * freq * tt) * np.exp(-tt * 22.0)
        return s

    if kind == "key_slide":
        dur = 0.72
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        rasp = bandpass_noise(n, 2000, 7500, seed=31) * (np.sin(np.pi * t / dur) ** 0.8)
        body = bandpass_noise(n, 450, 1400, seed=32) * (np.sin(np.pi * t / dur) ** 1.1)
        return (0.42 * rasp + 0.28 * body).astype(np.float32)

    if kind in ("pin_click", "pin_click_bright", "pin_drop"):
        dur = 0.14
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        mult = 1.0 + 0.08 * pitch_step if kind == "pin_click_bright" else (0.82 if kind == "pin_drop" else 1.0)
        tick = bandpass_noise(n, 2400, 9000, seed=40 + pitch_step) * np.exp(-t * 115.0)
        ring = (
            0.6 * np.sin(2 * np.pi * 2350 * mult * t)
            + 0.4 * np.sin(2 * np.pi * 4120 * mult * t)
        ) * np.exp(-t * 48.0)
        return (0.65 * tick + 0.50 * ring).astype(np.float32)

    if kind == "lock_jam":
        dur = 0.24
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        clunk = np.sin(2 * np.pi * (125 * np.exp(-t * 10.0)) * t) * np.exp(-t * 20.0)
        knock = bandpass_noise(n, 300, 1800, seed=55) * np.exp(-t * 55.0)
        metal = np.sin(2 * np.pi * 680 * t) * np.exp(-t * 32.0) * 0.35
        return (0.75 * clunk + 0.50 * knock + metal).astype(np.float32)

    if kind == "error_buzz":
        dur = 0.30
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        env = np.sin(np.pi * t / dur) ** 0.7
        s = (
            0.55 * np.sin(2 * np.pi * 155 * t)
            + 0.30 * np.sin(2 * np.pi * 163 * t)
            + 0.15 * np.sin(2 * np.pi * 310 * t)
        ) * env * 0.55
        return s.astype(np.float32)

    if kind == "align_chime":
        dur = 0.90
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        s = np.zeros(n, dtype=np.float32)
        for i, freq in enumerate([523.25, 659.25, 783.99, 1046.5]):
            delay = int(i * 0.045 * SR)
            tt = t[: n - delay]
            s[delay:] += 0.24 * np.sin(2 * np.pi * freq * tt) * np.exp(-tt * 3.8)
        return s

    if kind == "cylinder_turn":
        dur = 0.95
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        whir = bandpass_noise(n, 700, 2900, seed=71) * np.sin(np.pi * t / dur) * 0.32
        ticks = np.zeros(n, dtype=np.float32)
        for k in range(6):
            idx = int((0.10 + k * 0.12) * SR)
            ln = min(int(0.03 * SR), n - idx)
            tt = np.linspace(0, ln / SR, ln, endpoint=False)
            ticks[idx : idx + ln] += 0.32 * np.sin(2 * np.pi * 1900 * tt) * np.exp(-tt * 90.0)
        return (whir + ticks).astype(np.float32)

    if kind == "bolt_retract":
        dur = 0.42
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        slide = bandpass_noise(n, 900, 4200, seed=81) * np.exp(-((t - 0.12) / 0.08) ** 2) * 0.45
        i0 = int(0.18 * SR)
        tt = t[: n - i0]
        thunk = (
            0.85 * np.sin(2 * np.pi * (95 * np.exp(-tt * 12.0)) * tt) * np.exp(-tt * 15.0)
            + 0.45 * np.sin(2 * np.pi * 880 * tt) * np.exp(-tt * 34.0)
        )
        out = slide.copy()
        out[i0:] += thunk
        return out.astype(np.float32)

    if kind == "outro_swell":
        dur = 1.60
        n = int(dur * SR)
        t = np.linspace(0, dur, n, endpoint=False)
        env = np.sin(np.pi * t / dur) ** 1.3
        s = (
            0.40 * np.sin(2 * np.pi * 130.81 * t)
            + 0.30 * np.sin(2 * np.pi * 196.00 * t)
            + 0.22 * np.sin(2 * np.pi * 261.63 * t)
            + 0.14 * np.sin(2 * np.pi * 329.63 * t)
        ) * env * 0.55
        return s.astype(np.float32)

    return np.zeros(int(0.1 * SR), dtype=np.float32)


def make_ambient_bed(total_samples: int) -> np.ndarray:
    chords = [
        [220.00, 261.63, 329.63, 392.00],
        [174.61, 220.00, 261.63, 329.63],
        [130.81, 196.00, 246.94, 329.63],
        [196.00, 246.94, 293.66, 329.63],
    ]
    bed = np.zeros(total_samples, dtype=np.float32)
    chord_len = int(4.0 * SR)
    num_chords = (total_samples // chord_len) + 1
    for c_idx in range(num_chords):
        i0 = c_idx * chord_len
        i1 = min(total_samples, i0 + chord_len)
        ln = i1 - i0
        if ln <= 0:
            break
        tt = np.linspace(0, ln / SR, ln, endpoint=False)
        bar_env = np.minimum(tt / 0.25, 1.0) * np.minimum((ln / SR - tt) / 0.25, 1.0)
        pulse = 0.72 + 0.28 * np.sin(2 * np.pi * 1.0 * tt) ** 2
        sig = np.zeros(ln, dtype=np.float32)
        for f in chords[c_idx % len(chords)]:
            sig += np.sin(2 * np.pi * f * tt).astype(np.float32)
        bed[i0:i1] += (sig / 4.0) * bar_env * pulse
    fi = min(int(1.2 * SR), total_samples)
    fo = min(int(2.2 * SR), total_samples)
    bed[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)
    bed[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)
    return bed * 0.042


def decode_to_mono_44k(audio_path: Path) -> np.ndarray:
    cmd = [
        "ffmpeg", "-v", "error", "-y", "-i", str(audio_path),
        "-f", "f32le", "-acodec", "pcm_f32le",
        "-ac", "1", "-ar", str(SR), "pipe:1",
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, check=True)
    return np.frombuffer(res.stdout, dtype=np.float32).copy()


def mix_audio(voice_mp3: Path, tl: dict, out_wav: Path) -> float:
    voice_pcm = decode_to_mono_44k(voice_mp3)
    total_dur = max(float(tl["total_duration"]), len(voice_pcm) / SR + 0.1)
    tl["total_duration"] = round(total_dur, 3)
    total_samples = int(math.ceil(total_dur * SR))

    mix_L = np.zeros(total_samples, dtype=np.float32)
    mix_R = np.zeros(total_samples, dtype=np.float32)

    bed = make_ambient_bed(total_samples)
    mix_L += bed
    mix_R += bed

    pk = float(np.max(np.abs(voice_pcm))) + 1e-6
    v_norm = (voice_pcm / pk) * 0.80
    n_v = min(total_samples, len(v_norm))
    mix_L[:n_v] += v_norm[:n_v]
    mix_R[:n_v] += v_norm[:n_v]

    for seg in tl["segments"]:
        seg_start = float(seg["start"])
        seg_dur = float(seg["duration"])
        bright_step = 0
        for ev in seg.get("sfx", []):
            off = min(float(ev["offset"]), max(0.05, seg_dur - 0.15))
            ev_t = seg_start + off
            p_step = bright_step if ev["type"] == "pin_click_bright" else 0
            if ev["type"] == "pin_click_bright":
                bright_step += 1
            s = make_sfx(ev["type"], p_step) * float(ev.get("gain", 0.45))
            i0 = int(ev_t * SR)
            if 0 <= i0 < total_samples:
                i1 = min(total_samples, i0 + len(s))
                ln = i1 - i0
                mix_L[i0:i1] += s[:ln] * 0.96
                mix_R[i0:i1] += s[:ln] * 1.00

    stereo = np.stack([mix_L, mix_R], axis=1)
    peak = float(np.max(np.abs(stereo)))
    if peak > 0.92:
        stereo = np.tanh(stereo / peak * 1.15) * 0.90

    raw_wav = out_wav.with_name(out_wav.stem + "_raw.wav")
    int16 = (np.clip(stereo, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(str(raw_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(int16.tobytes())

    subprocess.run(
        [
            "ffmpeg", "-v", "error", "-y", "-i", str(raw_wav),
            "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
            "-ar", str(SR), "-ac", "2", str(out_wav),
        ],
        check=True,
    )
    raw_wav.unlink(missing_ok=True)
    return total_dur


# =============================================================================
# 2. DETERMINISTIC PLAYWRIGHT WEBGL -> FFMPEG 1080x1920 RENDERER
# =============================================================================
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_local_server(directory: Path):
    handler = functools.partial(QuietHandler, directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def launch_webgl_browser(p):
    candidates = [
        ("swiftshader", [
            "--enable-webgl", "--ignore-gpu-blocklist",
            "--use-gl=angle", "--use-angle=swiftshader",
            "--enable-unsafe-swiftshader", "--disable-dev-shm-usage",
        ]),
        ("d3d11", [
            "--enable-webgl", "--ignore-gpu-blocklist",
            "--use-gl=angle", "--use-angle=d3d11",
        ]),
        ("default", ["--enable-webgl", "--ignore-gpu-blocklist", "--disable-dev-shm-usage"]),
    ]
    if sys.platform.startswith("win"):
        candidates[0], candidates[1] = candidates[1], candidates[0]

    for label, args in candidates:
        try:
            browser = p.chromium.launch(headless=True, args=args)
            ctx = browser.new_context(viewport={"width": 720, "height": 1280}, device_scale_factor=1.5)
            page = ctx.new_page()
            rstr = page.evaluate(
                """() => {
                    const c = document.createElement('canvas');
                    const gl = c.getContext('webgl2') || c.getContext('webgl');
                    return gl ? gl.getParameter(gl.RENDERER) : 'NONE';
                }"""
            )
            ctx.close()
            if rstr and rstr != "NONE":
                print(f"[WebGL] Backend={label} ({rstr})", flush=True)
                return browser
            browser.close()
        except Exception as e:
            print(f"[WebGL] {label} failed: {e}", flush=True)
    raise RuntimeError("No WebGL backend available in Playwright Chromium.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True, help="Path to episode script JSON")
    ap.add_argument("--ses-dir", required=True, help="Path to Chatterbox output dir")
    ap.add_argument("--engine", required=True, help="Path to 3D engine directory")
    ap.add_argument("--out-dir", required=True, help="Output dir for .mp4, .jpg, .json")
    ap.add_argument("--fps", type=int, default=25, help="Output FPS (25 is crisp & fast on SwiftShader)")
    ap.add_argument("--crf", type=int, default=22, help="H.264 CRF (22 keeps Shorts crisp ~10-20 MB)")
    args = ap.parse_args()

    script_path = Path(args.script).resolve()
    ses_dir = Path(args.ses_dir).resolve()
    engine_dir = Path(args.engine).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    ep_script = json.loads(script_path.read_text(encoding="utf-8"))
    kod = ep_script["kod"]
    voice_mp3 = ses_dir / "voice_master.mp3"
    cb_tl_path = ses_dir / "chatterbox_timeline.json"
    if not voice_mp3.exists() or not cb_tl_path.exists():
        raise FileNotFoundError(f"Missing Chatterbox files for {kod} in {ses_dir}")

    tl = json.loads(cb_tl_path.read_text(encoding="utf-8"))
    # Merge episode metadata into timeline (builder, badges, title, subtitle)
    for k in ("builder", "badges", "eyebrow", "title", "subtitle"):
        if k in ep_script:
            tl[k] = ep_script[k]

    master_wav = out_dir / f"_{kod}_master.wav"
    total_dur = mix_audio(voice_mp3, tl, master_wav)
    print(f"[{kod}] Audio mixed: {total_dur:.2f}s (Chatterbox + Foley + -15 LUFS)", flush=True)

    out_mp4 = out_dir / f"{kod}.mp4"
    out_jpg = out_dir / f"{kod}.jpg"
    out_json = out_dir / f"{kod}.json"

    httpd, port = start_local_server(engine_dir)
    url = f"http://127.0.0.1:{port}/scene_universal.html"

    page_errors = []
    try:
        with sync_playwright() as p:
            browser = launch_webgl_browser(p)
            context = browser.new_context(
                viewport={"width": 720, "height": 1280},
                device_scale_factor=1.5,  # Exact 1080x1920!
            )
            page = context.new_page()
            page.on("pageerror", lambda err: page_errors.append(str(err)))
            page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}", flush=True) if msg.type == "error" else None)

            page.goto(url, wait_until="domcontentloaded")
            page.wait_for_function("() => typeof window.initEpisode === 'function'", timeout=30000)
            page.evaluate("([t, m]) => window.initEpisode(t, m)", [tl, ep_script])
            page.wait_for_timeout(150)

            if page_errors:
                raise RuntimeError(f"Page errors on init for {kod}: {page_errors}")

            # 1. Crisp 1080x1920 Hero Cover Thumbnail (.jpg) at t = 0.85s (Wide Establishing + Title Card!)
            page.evaluate("(t) => window.renderAt(t)", 0.85)
            page.screenshot(path=str(out_jpg), type="jpeg", quality=92, animations="disabled", timeout=60000)
            print(f"[{kod}] Thumbnail saved: {out_jpg.name}", flush=True)

            # 2. Full Deterministic Video Render piped to FFmpeg (1080x1920 H.264 + AAC)
            total_frames = int(round(total_dur * args.fps))
            ff_cmd = [
                "ffmpeg", "-y",
                "-f", "image2pipe",
                "-vcodec", "mjpeg",
                "-framerate", str(args.fps),
                "-i", "pipe:0",
                "-i", str(master_wav),
                "-c:v", "libx264",
                "-preset", "medium",
                "-crf", str(args.crf),
                "-pix_fmt", "yuv420p",
                "-c:a", "aac",
                "-b:a", "192k",
                "-movflags", "+faststart",
                "-shortest",
                str(out_mp4),
            ]
            ff_log_path = out_dir / f"_{kod}_ffmpeg.log"
            t0 = time.time()
            with open(ff_log_path, "wb") as ff_log:
                proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE, stderr=ff_log, stdout=subprocess.DEVNULL)
                for idx in range(total_frames):
                    ts = idx / args.fps
                    page.evaluate("(t) => window.renderAt(t)", ts)
                    try:
                        jpg_bytes = page.screenshot(type="jpeg", quality=90, animations="disabled", timeout=60000)
                    except Exception:
                        page.wait_for_timeout(300)
                        jpg_bytes = page.screenshot(type="jpeg", quality=90, animations="disabled", timeout=60000)
                    proc.stdin.write(jpg_bytes)
                    if (idx + 1) in (25, 100) or (idx + 1) % 250 == 0 or idx == total_frames - 1:
                        el = time.time() - t0
                        fps_c = (idx + 1) / max(0.001, el)
                        eta = (total_frames - idx - 1) / max(0.01, fps_c)
                        print(f"  [{kod}] {idx+1}/{total_frames} ({(idx+1)/total_frames*100:5.1f}%) | {fps_c:4.1f} f/s | ETA {eta:4.0f}s", flush=True)
                proc.stdin.close()
                rc = proc.wait()

            browser.close()
            if rc != 0:
                print(ff_log_path.read_text(encoding="utf-8", errors="ignore")[-2000:], flush=True)
                raise RuntimeError(f"FFmpeg failed with exit code {rc}")
            ff_log_path.unlink(missing_ok=True)
    finally:
        httpd.shutdown()
        master_wav.unlink(missing_ok=True)

    if page_errors:
        raise RuntimeError(f"Page errors during render for {kod}: {page_errors}")

    # 3. Write sunucu/yt_kuyruk metadata JSON card
    out_json.write_text(json.dumps(ep_script["yt_meta"], ensure_ascii=False, indent=2), encoding="utf-8")
    size_mb = out_mp4.stat().st_size / (1024 * 1024)
    print(f"NOT: {kod} hazır — {total_dur:.1f}s, {size_mb:.1f} MB ({ep_script['yt_meta']['publishAt']})", flush=True)


if __name__ == "__main__":
    main()
