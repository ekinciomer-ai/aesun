"""
4-Core Parallel Cloud WebGL Renderer for GitHub Actions (ubuntu-latest, PC-OFF 24/7!).

- Serves self-contained static dist/ on an ephemeral local HTTP port (no Vite / no Node required!)
- Renders stereo Concert Grand Piano audio via render_audio.py
- Splits frames evenly across N parallel Playwright Chromium workers (SwiftShader WebGL on Linux CPU,
  or hardware ANGLE on GPU) and encodes crisp 1080x1920 Lanczos H.264 segments in parallel
- Concatenates segments losslessly + muxes -14 LUFS stereo AAC audio -> YouTube Shorts ready MP4!
"""
import argparse
import base64
import concurrent.futures
import functools
import http.server
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from urllib.parse import urlencode

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_audio import render_midi_to_wav


def _chromium_args():
    if sys.platform.startswith("linux"):
        return [
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--use-gl=angle",
            "--use-angle=swiftshader",
            "--enable-unsafe-swiftshader",
            "--enable-webgl",
            "--ignore-gpu-blocklist",
            "--autoplay-policy=no-user-gesture-required",
        ]
    return [
        "--use-gl=angle",
        "--use-angle=d3d11",
        "--enable-webgl",
        "--ignore-gpu-blocklist",
        "--disable-gpu-sandbox",
        "--autoplay-policy=no-user-gesture-required",
    ]


def _render_segment_worker(args):
    (
        worker_id,
        page_url,
        midi_b64,
        midi_title,
        render_w,
        render_h,
        out_w,
        out_h,
        fps,
        frame_start,
        frame_end,
        seg_mp4,
    ) = args
    from playwright.sync_api import sync_playwright

    launch_kwargs = {"headless": True, "args": _chromium_args()}
    if not sys.platform.startswith("linux"):
        launch_kwargs["channel"] = "chrome"

    t0 = time.time()
    count = frame_end - frame_start
    with sync_playwright() as p:
        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": render_w, "height": render_h}, device_scale_factor=1)
        page.goto(page_url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_function("() => window.__sheetBounce && window.__sheetBounce.ready === true", timeout=60000)
        page.evaluate(
            "async ([b64, title]) => { await window.__sheetBounce.loadMidiBase64(b64, title); }",
            [midi_b64, midi_title],
        )

        cdp = page.context.new_cdp_session(page)
        vf = f"scale={out_w}:{out_h}:flags=lanczos" if (render_w != out_w or render_h != out_h) else "null"
        ff_cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", str(fps), "-i", "-",
            "-vf", vf,
            "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-maxrate", "6M", "-bufsize", "12M",
            "-pix_fmt", "yuv420p", "-profile:v", "high",
            "-an", seg_mp4,
        ]
        ff = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, bufsize=0)

        for local_i, frame_idx in enumerate(range(frame_start, frame_end)):
            t_sec = frame_idx / float(fps)
            page.evaluate("(t) => window.__sheetBounce.setTime(t)", t_sec)
            shot = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 92})
            jpg_bytes = base64.b64decode(shot["data"])
            mv = memoryview(jpg_bytes)
            for off in range(0, len(mv), 65536):
                ff.stdin.write(mv[off:off + 65536])

            if (local_i + 1) % 100 == 0 or (local_i + 1) == count:
                el = max(0.01, time.time() - t0)
                rate = (local_i + 1) / el
                print(f"  [W{worker_id}] {local_i + 1}/{count} frames ({rate:.2f} fps)", flush=True)

        ff.stdin.close()
        ret = ff.wait()
        browser.close()
        if ret != 0:
            raise RuntimeError(f"Worker {worker_id} ffmpeg exited {ret}")
    return seg_mp4


def render_cloud_video(
    midi_path: str,
    out_mp4: str,
    theme: str = "sky_clouds",
    camera: str = "cinematic",
    crust: str = "",
    delay: float = 1.15,
    render_w: int = 720,
    render_h: int = 1280,
    out_w: int = 1080,
    out_h: int = 1920,
    fps: int = 30,
    workers: int = 4,
    max_seconds: float = 0.0,
):
    midi_abs = os.path.abspath(midi_path)
    out_abs = os.path.abspath(out_mp4)
    os.makedirs(os.path.dirname(out_abs), exist_ok=True)
    tmp_dir = tempfile.mkdtemp(prefix="sb_cloud_")
    wav_path = os.path.join(tmp_dir, "audio.wav")

    print(f"[1/3] Rendering Concert Grand Piano audio from {os.path.basename(midi_abs)}...", flush=True)
    audio_dur = render_midi_to_wav(midi_abs, wav_path, lead_in=0.35, tail_out=3.0)

    dist_dir = os.path.join(ROOT_DIR, "dist")
    if not os.path.exists(os.path.join(dist_dir, "index.html")):
        raise RuntimeError(f"Missing dist/index.html at {dist_dir}")

    class _QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    handler = functools.partial(_QuietHandler, directory=dist_dir)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    base_url = f"http://127.0.0.1:{port}"
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    try:
        with open(midi_abs, "rb") as f:
            midi_b64 = base64.b64encode(f.read()).decode("ascii")
        midi_title = os.path.splitext(os.path.basename(midi_abs))[0]

        qdict = {
            "render": "1",
            "theme": theme,
            "camera": camera,
            "delay": str(delay),
        }
        if crust:
            qdict["crust"] = crust
        page_url = f"{base_url}/?{urlencode(qdict)}"

        total_dur = min(audio_dur, max_seconds) if max_seconds > 0 else audio_dur
        total_frames = int(round(total_dur * fps))
        n_workers = max(1, min(workers, total_frames // 30 or 1))
        print(
            f"[2/3] Parallel Cloud Render ({render_w}x{render_h} -> {out_w}x{out_h} @ {fps}fps | "
            f"{total_frames} frames | {total_dur:.2f}s | {n_workers} workers | theme={theme})",
            flush=True,
        )

        jobs = []
        chunk = (total_frames + n_workers - 1) // n_workers
        for w in range(n_workers):
            fs = w * chunk
            fe = min(total_frames, fs + chunk)
            if fs >= fe:
                continue
            seg_path = os.path.join(tmp_dir, f"seg_{w:02d}.mp4")
            jobs.append((
                w, page_url, midi_b64, midi_title,
                render_w, render_h, out_w, out_h, fps,
                fs, fe, seg_path,
            ))

        t_start = time.time()
        with concurrent.futures.ProcessPoolExecutor(max_workers=len(jobs)) as ex:
            seg_paths = list(ex.map(_render_segment_worker, jobs))

        concat_txt = os.path.join(tmp_dir, "concat.txt")
        with open(concat_txt, "w", encoding="utf-8") as cf:
            for sp in seg_paths:
                cf.write(f"file '{sp}'\n")

        print("[3/3] Concatenating segments & muxing -14 LUFS stereo piano audio...", flush=True)
        mux_cmd = [
            "ffmpeg", "-y", "-v", "warning",
            "-f", "concat", "-safe", "0", "-i", concat_txt,
            "-i", wav_path,
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy",
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart",
            "-shortest",
            out_abs,
        ]
        subprocess.check_call(mux_cmd)
        elapsed = time.time() - t_start
        size_mb = os.path.getsize(out_abs) / (1024 * 1024)
        print(f"SUCCESS! Cloud rendered {out_abs} ({size_mb:.2f} MB) in {elapsed:.1f}s ({total_frames/max(1,elapsed):.1f} eff fps)", flush=True)
        return total_dur
    finally:
        httpd.shutdown()
        httpd.server_close()
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="4-core parallel cloud 3D Sheet Bounce renderer")
    ap.add_argument("--midi", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--theme", default="sky_clouds")
    ap.add_argument("--camera", default="cinematic")
    ap.add_argument("--crust", default="")
    ap.add_argument("--delay", type=float, default=1.15)
    ap.add_argument("--render-w", type=int, default=720)
    ap.add_argument("--render-h", type=int, default=1280)
    ap.add_argument("--out-w", type=int, default=1080)
    ap.add_argument("--out-h", type=int, default=1920)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--max-seconds", type=float, default=0.0)
    a = ap.parse_args()
    render_cloud_video(
        midi_path=a.midi, out_mp4=a.out, theme=a.theme, camera=a.camera,
        crust=a.crust, delay=a.delay, render_w=a.render_w, render_h=a.render_h,
        out_w=a.out_w, out_h=a.out_h, fps=a.fps, workers=a.workers,
        max_seconds=a.max_seconds,
    )
