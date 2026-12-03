"""
100% Cloud-Native Daily Sheet Bounce 3D Producer + LVL MAX (@lvlmaxtv) View Tracker.
Runs on GitHub Actions (ubuntu-latest) with ZERO local PC required!

- Tracks live @lvlmaxtv Shorts views & daily growth -> sunucu/sheet_bounce/LVL_MAX_IZLENME_RAPORU.md
- Selects the next non-repeating (Song + 10 Eye-Friendly 3D Worlds + Camera)
- Renders crisp 1080x1920 MP4 + climax JPG via 4-core parallel cloud_render.py
- Writes sunucu/yt_kuyruk/LM_SB_*.json + .mp4 + .jpg for automatic upload by yt_kuyruk.yml!
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone, timedelta

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SB_ROOT = os.path.dirname(SCRIPT_DIR)                 # .../sunucu/sheet_bounce
REPO_ROOT = os.path.dirname(os.path.dirname(SB_ROOT)) # repo root
MIDI_DIR = os.path.join(SB_ROOT, "dist", "midi")
HISTORY_PATH = os.path.join(SB_ROOT, "daily_history.json")
REPORT_PATH = os.path.join(SB_ROOT, "LVL_MAX_IZLENME_RAPORU.md")
KUYRUK_DIR = os.path.join(REPO_ROOT, "sunucu", "yt_kuyruk")

sys.path.insert(0, SCRIPT_DIR)
from cloud_render import render_cloud_video
import track_lvl_views as tracker

IST = timezone(timedelta(hours=3))

SONGS = [
    {
        "slug": "midnight_avenue_ballad",
        "midi": "midnight-avenue-ballad.mid",
        "title": "Late Night 3D GPS Piano Ride Through the City",
        "composer": "Original Composition (CC0 / Royalty-Free)",
        "delay": 1.45,
        "tags": ["piano", "gps", "3d city", "sheet music", "emotional piano", "satisfying", "shorts"],
    },
    {
        "slug": "skyline_drift_piano",
        "midi": "skyline-drift-piano.mid",
        "title": "Midnight Bridge Piano Groove That Builds Up",
        "composer": "Original Composition (CC0 / Royalty-Free)",
        "delay": 1.25,
        "tags": ["piano", "bridge", "groove", "3d animation", "sheet music", "satisfying", "shorts"],
    },
    {
        "slug": "vivaldi_winter_storm",
        "midi": "vivaldi-winter-storm.mid",
        "title": "Vivaldi's Winter Storm Shatters the Ice",
        "composer": "Antonio Vivaldi (Public Domain, 1725)",
        "delay": 0.95,
        "tags": ["vivaldi", "winter", "four seasons", "piano", "satisfying", "3d", "shorts"],
    },
    {
        "slug": "bach_toccata_dm",
        "midi": "bach-toccata-dm.mid",
        "title": "Bach Toccata in D Minor Tears Open the Crust",
        "composer": "Johann Sebastian Bach (Public Domain, c. 1708)",
        "delay": 1.15,
        "tags": ["bach", "toccata", "piano", "classical music", "3d", "satisfying", "shorts"],
    },
    {
        "slug": "chopin_nocturne_op9",
        "midi": "chopin-nocturne-op9.mid",
        "title": "Chopin Nocturne Op. 9 No. 2 Above Vanishing Clouds",
        "composer": "Frederic Chopin (Public Domain, 1832)",
        "delay": 1.65,
        "tags": ["chopin", "nocturne", "piano", "relaxing", "clouds", "3d", "shorts"],
    },
    {
        "slug": "turbo_rush_etude",
        "midi": "turbo-rush-etude.mid",
        "title": "Piano That Gets Faster Until the Floor Breaks",
        "composer": "Original Composition (CC0 / Royalty-Free)",
        "delay": 0.90,
        "tags": ["rush piano", "fast piano", "impossible piano", "3d animation", "satisfying", "shorts"],
    },
    {
        "slug": "moonlight_presto",
        "midi": "moonlight-presto.mid",
        "title": "Beethoven Moonlight Sonata 3rd Mvt at Full Speed",
        "composer": "Ludwig van Beethoven (Public Domain, 1801)",
        "delay": 0.90,
        "tags": ["beethoven", "moonlight sonata", "piano", "fast piano", "satisfying", "3d", "shorts"],
    },
    {
        "slug": "fur_elise_virtuoso",
        "midi": "fur-elise-virtuoso.mid",
        "title": "Fur Elise Starts Calm Then Breaks the Ground",
        "composer": "Ludwig van Beethoven (Public Domain, 1810)",
        "delay": 1.15,
        "tags": ["fur elise", "beethoven", "piano", "3d", "satisfying", "classical", "shorts"],
    },
    {
        "slug": "paganini_caprice_24",
        "midi": "paganini-caprice-24.mid",
        "title": "Paganini Caprice 24 on Collapsing 3D Notes",
        "composer": "Niccolo Paganini (Public Domain, 1820)",
        "delay": 0.95,
        "tags": ["paganini", "caprice 24", "piano", "virtuoso", "satisfying", "3d", "shorts"],
    },
    {
        "slug": "mozart_turkish_march",
        "midi": "mozart-turkish-march.mid",
        "title": "Mozart's Turkish March on Breaking 3D Ground",
        "composer": "Wolfgang Amadeus Mozart (Public Domain, 1783)",
        "delay": 1.05,
        "tags": ["mozart", "turkish march", "piano", "sheet music", "3d animation", "satisfying", "shorts"],
    },
    {
        "slug": "moonlight_sonata_1st",
        "midi": "moonlight-sonata.mid",
        "title": "Moonlight Sonata Floating Over Ancient Glowing Ruins",
        "composer": "Ludwig van Beethoven (Public Domain, 1801)",
        "delay": 1.80,
        "tags": ["moonlight sonata", "beethoven", "relaxing piano", "3d", "satisfying", "shorts"],
    },
]

THEMES = [
    {
        "id": "sky_clouds",
        "name": "Fragmented Sky Clouds (Vanish on Touch)",
        "emoji": "☁️",
        "desc": "Bouncing piano orbs land directly on volumetric 3D clouds that gently blush with color and evaporate into drifting mist.",
    },
    {
        "id": "glacier",
        "name": "Cracking Arctic Glacier",
        "emoji": "🧊",
        "desc": "Every piano note cracks the 3D glacier plates with calm azure and amber fissures.",
    },
    {
        "id": "neon_highway",
        "name": "Midnight Ocean Suspension Bridge",
        "emoji": "🌉",
        "desc": "Piano notes race along an illuminated 3D suspension bridge spanning a calm twilight ocean.",
    },
    {
        "id": "marble",
        "name": "Kintsugi Black & Gold Marble",
        "emoji": "✨",
        "desc": "Each hit splits dark obsidian marble with warm liquid Kintsugi gold and amethyst seams.",
    },
    {
        "id": "parchment_ink",
        "name": "Antique Cream Parchment & Gold Ink",
        "emoji": "📜",
        "desc": "Timeless sheet music springs to life on warm antique parchment with royal teal and gilded amber orbs.",
    },
    {
        "id": "forest",
        "name": "Ancient Moss Temple Stone",
        "emoji": "🌿",
        "desc": "Ancient mossy temple stone fractures softly in organic sage emerald and warm autumn amber light.",
    },
    {
        "id": "gps_city",
        "name": "3D GPS Navigation City Streets",
        "emoji": "🗺️",
        "desc": "Piano orbs bounce down a 3D GPS navigation avenue with glowing route arrows, skyline towers, and street pins.",
    },
    {
        "id": "cosmos",
        "name": "Deep Space Nebula Asteroid",
        "emoji": "🌌",
        "desc": "Drifting cosmic asteroid crust fractures in calm sapphire and starlight gold across deep space.",
    },
    {
        "id": "volcanic",
        "name": "Volcanic Obsidian & Ember Crust",
        "emoji": "🌋",
        "desc": "Dark volcanic obsidian splits open along ember-orange and ice-teal tectonic seams.",
    },
    {
        "id": "cyber",
        "name": "Rainy Night Asphalt",
        "emoji": "🌃",
        "desc": "Rainy midnight asphalt fractures with gentle seafoam and warm coral light trails.",
    },
]

CAMERAS = ["cinematic", "corridor", "diagonal", "cinematic", "side"]


def load_history():
    if os.path.exists(HISTORY_PATH):
        try:
            with open(HISTORY_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"runs": []}


def save_history(hist):
    with open(HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(hist, f, ensure_ascii=False, indent=2)


def pick_next_combo(hist, force_song=None, force_theme=None):
    runs = hist.get("runs", [])
    recent_songs = [r["song"] for r in runs[-len(SONGS) + 1:]] if runs else []
    recent_themes = [r["theme"] for r in runs[-len(THEMES) + 1:]] if runs else []
    last_cam = runs[-1].get("camera", "") if runs else ""

    if force_song:
        song = next((s for s in SONGS if s["slug"] == force_song), SONGS[0])
    else:
        avail = [s for s in SONGS if s["slug"] not in recent_songs]
        song = avail[0] if avail else SONGS[len(runs) % len(SONGS)]

    if force_theme:
        theme = next((t for t in THEMES if t["id"] == force_theme), THEMES[0])
    else:
        avail_t = [t for t in THEMES if t["id"] not in recent_themes]
        theme = avail_t[0] if avail_t else THEMES[len(runs) % len(THEMES)]

    cam = CAMERAS[len(runs) % len(CAMERAS)]
    if cam == last_cam:
        cam = CAMERAS[(len(runs) + 1) % len(CAMERAS)]
    return song, theme, cam


def next_free_publish_at(hist, hour=17):
    now = datetime.now(IST)
    target = now.replace(hour=hour, minute=0, second=0, microsecond=0)
    if target <= now + timedelta(minutes=30):
        target = target + timedelta(days=1)
    used_days = set()
    for r in hist.get("runs", []):
        pa = r.get("publish_at") or ""
        if len(pa) >= 10:
            used_days.add(pa[:10])
    while target.strftime("%Y-%m-%d") in used_days:
        target = target + timedelta(days=1)
    return target.isoformat(timespec="seconds")


def extract_thumbnail(mp4_path: str, jpg_path: str):
    dur_str = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", mp4_path
    ], text=True).strip()
    dur = float(dur_str) if dur_str else 40.0
    seek = max(3.0, dur * 0.62)
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{seek:.2f}",
        "-i", mp4_path, "-vframes", "1", "-q:v", "2", jpg_path
    ])
    return dur


def main():
    ap = argparse.ArgumentParser(description="Cloud-native daily Sheet Bounce 3D producer & view tracker")
    ap.add_argument("--song", default="")
    ap.add_argument("--theme", default="")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--publish-hour", type=int, default=17)
    ap.add_argument("--track-only", action="store_true", help="Only update view-count report without rendering")
    args = ap.parse_args()

    # 1. Always track live @lvlmaxtv view counts first!
    try:
        tracker.main()
    except Exception as e:
        print(f"WARN: view tracker failed (continuing production): {e}", flush=True)

    summary_lines = []
    if os.path.exists(REPORT_PATH):
        summary_lines.append(open(REPORT_PATH, encoding="utf-8").read())

    if args.track_only:
        _write_step_summary("\n".join(summary_lines))
        return

    # 2. Pick next non-repeating (Song + 3D World + Camera) & next free 17:00 IST date
    hist = load_history()
    song, theme, cam = pick_next_combo(hist, args.song or None, args.theme or None)
    pub_at = next_free_publish_at(hist, hour=args.publish_hour)
    pub_tag = pub_at[:10].replace("-", "")
    seq_n = len(hist.get("runs", [])) + 1
    kod = f"LM_SB_{pub_tag}_{seq_n:02d}_{song['slug'].upper()[:12]}"

    os.makedirs(KUYRUK_DIR, exist_ok=True)
    out_mp4 = os.path.join(KUYRUK_DIR, f"{kod}.mp4")
    out_jpg = os.path.join(KUYRUK_DIR, f"{kod}.jpg")
    out_json = os.path.join(KUYRUK_DIR, f"{kod}.json")
    midi_path = os.path.join(MIDI_DIR, song["midi"])

    print(f"=== CLOUD SHEET BOUNCE PRODUCER (PC-FREE 24/7) ===", flush=True)
    print(f"Code:       {kod}", flush=True)
    print(f"Song:       {song['title']} ({song['midi']})", flush=True)
    print(f"3D World:   {theme['name']} ({theme['id']})", flush=True)
    print(f"Camera:     {cam} | PublishAt: {pub_at}", flush=True)

    render_cloud_video(
        midi_path=midi_path,
        out_mp4=out_mp4,
        theme=theme["id"],
        camera=cam,
        delay=song["delay"],
        render_w=720,
        render_h=1280,
        out_w=1080,
        out_h=1920,
        fps=args.fps,
        workers=args.workers,
    )
    dur = extract_thumbnail(out_mp4, out_jpg)
    size_mb = os.path.getsize(out_mp4) / (1024 * 1024)
    if size_mb > 92.0:
        raise RuntimeError(f"MP4 too large ({size_mb:.1f} MB > 92 MB)")

    title = f"{song['title']} {theme['emoji']} | 3D Piano #shorts"[:100]
    desc = (
        f"{song['title']} — 3D Sheet Bounce Piano in {theme['name']}!\n\n"
        f"{theme['desc']}\n"
        f"Which song and 3D world should we render next? Comment below!\n\n"
        f"Music: {song['composer']} — performed with Salamander Grand Piano (CC-BY-3.0)\n"
        f"Visuals: Custom 3D WebGL procedural world ({theme['name']})\n\n"
        f"#piano #sheetmusic #3danimation #satisfying #shorts"
    )
    payload = {
        "kod": kod,
        "kanal": "LM",
        "tur": "Short",
        "seri": "Sheet Bounce 3D",
        "baslik": title,
        "aciklama": desc,
        "etiketler": song["tags"] + [theme["id"], "lvl max", "3d piano"],
        "kategori": "10",
        "publishAt": pub_at,
        "sentetik": False,
        "kaynaklar": [
            f"3D procedural WebGL scene ({theme['name']})",
            f"Musical score: {song['composer']}",
        ],
        "muzik_lisans": f"{song['composer']} + Salamander Grand Piano samples (CC-BY-3.0, zero copyright claim)",
        "ureten": "GitHub Actions Cloud",
    }
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    hist.setdefault("runs", []).append({
        "date": datetime.now(IST).isoformat(timespec="seconds"),
        "kod": kod,
        "song": song["slug"],
        "theme": theme["id"],
        "camera": cam,
        "duration": round(dur, 2),
        "size_mb": round(size_mb, 2),
        "published_lvl": True,
        "publish_at": pub_at,
        "source": "github_actions_cloud",
    })
    save_history(hist)

    # Re-run report so newly queued video appears in the table too
    try:
        tracker.main()
    except Exception:
        pass

    summary_lines.insert(0, (
        f"## 🎬 Bugün Bulutta Üretilen Yeni LVL MAX Videosu\n"
        f"- **Kod:** `{kod}`\n"
        f"- **3D Dünya:** {theme['emoji']} **{theme['name']}** (`{theme['id']}`)\n"
        f"- **Parça:** {song['title']} (`{song['midi']}`)\n"
        f"- **Teknik:** `1080×1920`, `{args.fps} fps`, `{dur:.1f} sn`, `{size_mb:.1f} MB`, `-14 LUFS`\n"
        f"- **Planlı Yayın (LVL MAX):** `{pub_at}`\n\n---\n"
    ))
    _write_step_summary("\n".join(summary_lines))
    print(f"DONE! Queued {kod} ({size_mb:.1f} MB, {dur:.1f}s) for {pub_at}", flush=True)


def _write_step_summary(md: str):
    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        with open(sp, "a", encoding="utf-8") as f:
            f.write(md + "\n")


if __name__ == "__main__":
    main()
