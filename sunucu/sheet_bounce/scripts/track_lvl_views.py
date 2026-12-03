"""
LVL MAX (@lvlmaxtv) YouTube Shorts View-Count & Performance Tracker.

Fetches live view counts, likes, and comments from https://www.youtube.com/@lvlmaxtv/shorts
using yt-dlp (zero API quota needed), matches videos against Sheet Bounce 3D production history
(output/daily_history.json), logs daily snapshots to output/lvl_analytics.json, and generates
a clean summary report at output/LVL_MAX_IZLENME_RAPORU.md.

Usage:
    python scripts/track_lvl_views.py
"""
import json
import os
import subprocess
import sys
from datetime import datetime, timezone, timedelta

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_out_dir = os.path.join(ROOT_DIR, "output") if os.path.isdir(os.path.join(ROOT_DIR, "output")) else ROOT_DIR
HISTORY_PATH = os.path.join(_out_dir, "daily_history.json")
ANALYTICS_PATH = os.path.join(_out_dir, "lvl_analytics.json")
REPORT_PATH = os.path.join(_out_dir, "LVL_MAX_IZLENME_RAPORU.md")
CHANNEL_URL = "https://www.youtube.com/@lvlmaxtv/shorts"
IST = timezone(timedelta(hours=3))


def fetch_channel_shorts(limit: int = 40):
    cmd = [
        "yt-dlp",
        "--flat-playlist",
        "--dump-json",
        "--playlist-end", str(limit),
        CHANNEL_URL,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    videos = []
    for line in res.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        vid = d.get("id") or ""
        if not vid:
            continue
        videos.append({
            "id": vid,
            "title": d.get("title") or "",
            "views": int(d.get("view_count") or 0),
            "url": f"https://www.youtube.com/shorts/{vid}",
            "duration": d.get("duration"),
        })
    return videos


def load_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return default


def match_theme(title: str, history_runs: list):
    tl = title.lower()
    for r in history_runs:
        slug_words = [w for w in r.get("song", "").split("_") if len(w) > 3]
        if slug_words and sum(1 for w in slug_words if w in tl) >= max(1, len(slug_words) - 1):
            return r.get("theme", "unknown"), r.get("kod", "")
    # Fallback emoji/keyword match
    mapping = [
        ("☁", "sky_clouds"), ("cloud", "sky_clouds"),
        ("🗺", "gps_city"), ("gps", "gps_city"),
        ("🌉", "neon_highway"), ("bridge", "neon_highway"),
        ("📜", "parchment_ink"), ("parchment", "parchment_ink"),
        ("🌋", "volcanic"), ("lava", "volcanic"),
        ("🧊", "glacier"), ("ice", "glacier"), ("winter", "glacier"),
        ("✨", "marble"), ("gold", "marble"),
        ("🌿", "forest"), ("ruins", "forest"),
        ("🌌", "cosmos"), ("space", "cosmos"),
        ("🌃", "cyber"), ("asphalt", "cyber"),
    ]
    for key, theme_id in mapping:
        if key in tl:
            return theme_id, ""
    return "other", ""


def main():
    now_ist = datetime.now(IST)
    hist = load_json(HISTORY_PATH, {"runs": []})
    runs = hist.get("runs", [])
    analytics = load_json(ANALYTICS_PATH, {"snapshots": [], "latest_by_id": {}})
    prev_by_id = analytics.get("latest_by_id", {})

    videos = fetch_channel_shorts(limit=40)
    total_views = 0
    sheet_bounce_videos = []
    theme_stats = {}

    enriched = []
    for v in videos:
        vid = v["id"]
        views = v["views"]
        prev_views = int(prev_by_id.get(vid, {}).get("views", views))
        delta = views - prev_views
        theme, kod = match_theme(v["title"], runs)
        is_sb = ("3d piano" in v["title"].lower() or "sheet" in v["title"].lower() or kod != "")
        item = {
            **v,
            "delta": delta,
            "theme": theme,
            "kod": kod,
            "is_sheet_bounce": is_sb,
        }
        enriched.append(item)
        total_views += views
        if is_sb:
            sheet_bounce_videos.append(item)
            ts = theme_stats.setdefault(theme, {"count": 0, "views": 0, "max_views": 0})
            ts["count"] += 1
            ts["views"] += views
            ts["max_views"] = max(ts["max_views"], views)

    snapshot = {
        "timestamp": now_ist.isoformat(timespec="seconds"),
        "channel_shorts_checked": len(enriched),
        "total_views_checked": total_views,
        "sheet_bounce_live_count": len(sheet_bounce_videos),
        "sheet_bounce_total_views": sum(v["views"] for v in sheet_bounce_videos),
        "top_sheet_bounce": sorted(sheet_bounce_videos, key=lambda x: x["views"], reverse=True)[:10],
        "top_channel": sorted(enriched, key=lambda x: x["views"], reverse=True)[:10],
        "theme_stats": theme_stats,
    }

    analytics["snapshots"].append(snapshot)
    analytics["snapshots"] = analytics["snapshots"][-90:]  # Keep last 90 daily snapshots
    analytics["latest_by_id"] = {v["id"]: {"title": v["title"], "views": v["views"], "theme": v["theme"]} for v in enriched}
    analytics["updated_at"] = snapshot["timestamp"]

    os.makedirs(os.path.dirname(ANALYTICS_PATH), exist_ok=True)
    with open(ANALYTICS_PATH, "w", encoding="utf-8") as f:
        json.dump(analytics, f, ensure_ascii=False, indent=2)

    # Write clean human-readable Markdown report
    lines = [
        f"# LVL MAX (`@lvlmaxtv`) Günlük İzlenme Takip Raporu",
        f"- **Güncelleme:** `{snapshot['timestamp']}`",
        f"- **Kontrol Edilen Son Shorts:** `{snapshot['channel_shorts_checked']}` | **Toplam İzlenme:** `{snapshot['total_views_checked']:,}`",
        f"- **Yayındaki Sheet Bounce 3D Shorts:** `{snapshot['sheet_bounce_live_count']}` | **Sheet Bounce Toplam İzlenme:** `{snapshot['sheet_bounce_total_views']:,}`",
        f"- **Kuyruktaki / Üretilen Sheet Bounce Videoları:** `{len(runs)}`",
        "",
        "## 1. Sheet Bounce 3D Performansı",
    ]
    if sheet_bounce_videos:
        lines.append("| Video | 3D Dünya | İzlenme | Değişim | Link |")
        lines.append("|---|---|---:|---:|---|")
        for v in sorted(sheet_bounce_videos, key=lambda x: x["views"], reverse=True):
            d_str = f"+{v['delta']:,}" if v["delta"] > 0 else f"{v['delta']:,}"
            lines.append(f"| {v['title'][:58]} | `{v['theme']}` | **{v['views']:,}** | {d_str} | [Shorts]({v['url']}) |")
    else:
        lines.append("_Henüz yayına açılmış Sheet Bounce 3D Shorts yok (ilk videolar 17:00 / 19:00 planlı yayınında açılacak)._")

    lines.append("")
    lines.append("## 2. Kuyruktaki & Planlı Sheet Bounce Videoları")
    lines.append("| Kod | 3D Dünya | Parça | Planlı Yayın |")
    lines.append("|---|---|---|---|")
    for r in runs[-10:]:
        lines.append(f"| `{r.get('kod','')}` | `{r.get('theme','')}` | `{r.get('song','')}` | `{r.get('publish_at','-')}` |")

    lines.append("")
    lines.append("## 3. Kanaldaki Son En Çok İzlenen Shorts (Referans)")
    lines.append("| Video | İzlenme | Değişim | Link |")
    lines.append("|---|---:|---:|---|")
    for v in snapshot["top_channel"][:8]:
        d_str = f"+{v['delta']:,}" if v["delta"] > 0 else f"{v['delta']:,}"
        lines.append(f"| {v['title'][:58]} | {v['views']:,} | {d_str} | [Shorts]({v['url']}) |")

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"=== LVL MAX VIEW TRACKER ({snapshot['timestamp']}) ===")
    print(f"Channel Shorts scanned: {snapshot['channel_shorts_checked']} | Total views: {snapshot['total_views_checked']:,}")
    print(f"Sheet Bounce 3D live:   {snapshot['sheet_bounce_live_count']} | Total SB views: {snapshot['sheet_bounce_total_views']:,}")
    if theme_stats:
        ranked = sorted(theme_stats.items(), key=lambda kv: kv[1]["views"] / max(1, kv[1]["count"]), reverse=True)
        print("Top 3D Worlds by avg views:", ", ".join(f"{k}={v['views']//max(1,v['count']):,}" for k, v in ranked[:5]))
    print(f"Saved -> {REPORT_PATH}")


if __name__ == "__main__":
    main()
