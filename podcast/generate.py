#!/usr/bin/env python3
"""
Podcast generator: collects new summaries since the last run, generates a
daily audio episode with macOS say + afconvert, and publishes it to the
podcast-feed GitHub Pages repo via feed.xml + episodes.json.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
PODCAST_REPO = Path.home() / "Claude-projects/podcast-feed"
AUDIO_DIR = PODCAST_REPO / "audio"
FEED_XML = PODCAST_REPO / "feed.xml"
EPISODES_JSON = PODCAST_REPO / "episodes.json"
LAST_RUN_FILE = SCRIPT_DIR / ".last_run"

BASE_URL = "https://szelliot00-wq.github.io/podcast-feed"
PODCAST_TITLE = "Steve's Daily Digest"
PODCAST_DESC = "Daily summaries of YouTube videos and articles"
FEED_MAX_EPISODES = 30
VOICE = "Shelley (English (UK))"

YT_SUMMARIES = PROJECT_DIR / "youtube-summarizer/summaries"
ARTICLE_SUMMARIES = PROJECT_DIR / "summaries/articles"


def get_last_run() -> datetime | None:
    if not LAST_RUN_FILE.exists():
        return None
    try:
        return datetime.fromisoformat(LAST_RUN_FILE.read_text().strip())
    except ValueError:
        return None


def set_last_run(dt: datetime) -> None:
    LAST_RUN_FILE.write_text(dt.isoformat())


def find_new_summaries(since: datetime) -> list[dict]:
    items: list[dict] = []

    for path in sorted(YT_SUMMARIES.rglob("*.md")):
        if path.name == ".gitkeep":
            continue
        if datetime.fromtimestamp(path.stat().st_mtime) > since:
            item = _parse_md(path, "youtube")
            if item:
                items.append(item)

    for path in sorted(ARTICLE_SUMMARIES.glob("*.md")):
        if datetime.fromtimestamp(path.stat().st_mtime) > since:
            item = _parse_md(path, "article")
            if item:
                items.append(item)

    return items


def _parse_md(path: Path, source: str) -> dict | None:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError:
        return None
    lines = content.splitlines()
    if not lines:
        return None
    title = lines[0].lstrip("# ").strip()
    return {"title": title, "content": content, "source": source}


def _md_to_speech(md: str) -> str:
    text = re.sub(r'^(Video ID:|Source:).*$', '', md, flags=re.MULTILINE)
    text = re.sub(r'https?://\S+', '', text)
    text = re.sub(r'^#{1,6}\s+(.*)', r'\1.', text, flags=re.MULTILINE)
    text = re.sub(r'^\s*[-*]\s+', '. ', text, flags=re.MULTILINE)
    text = re.sub(r'\*{1,3}([^*]+)\*{1,3}', r'\1', text)
    text = re.sub(r'`[^`]+`', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def build_episode_text(items: list[dict], date_label: str) -> str:
    yt = [i for i in items if i["source"] == "youtube"]
    articles = [i for i in items if i["source"] == "article"]

    parts: list[str] = [
        f"Steve's Daily Digest for {date_label}. "
        f"{len(items)} item{'s' if len(items) != 1 else ''} today."
    ]

    if yt:
        parts.append(f"YouTube summaries. {len(yt)} video{'s' if len(yt) != 1 else ''}.")
        for i, item in enumerate(yt, 1):
            parts.append(item["title"] + ".")
            parts.append(_md_to_speech(item["content"]))
            if i < len(yt):
                parts.append("Next.")

    if articles:
        parts.append(f"Articles. {len(articles)} article{'s' if len(articles) != 1 else ''}.")
        for i, item in enumerate(articles, 1):
            parts.append(item["title"] + ".")
            parts.append(_md_to_speech(item["content"]))
            if i < len(articles):
                parts.append("Next.")

    parts.append("That's all for today.")
    return "\n\n".join(parts)


def get_audio_duration(path: Path) -> int:
    try:
        out = subprocess.run(
            ["afinfo", str(path)], capture_output=True, text=True, timeout=10
        )
        m = re.search(r'estimated duration: ([\d.]+) sec', out.stdout + out.stderr)
        if m:
            return int(float(m.group(1)))
    except Exception:
        pass
    return 0


def generate_audio(text: str, output_m4a: Path) -> bool:
    with tempfile.NamedTemporaryFile(
        suffix=".txt", mode="w", encoding="utf-8", delete=False
    ) as f:
        f.write(text)
        txt = Path(f.name)

    aiff = output_m4a.with_suffix(".aiff")
    try:
        subprocess.run(
            ["say", "-v", VOICE, "-f", str(txt), "-o", str(aiff)],
            check=True, timeout=600,
        )
        subprocess.run(
            ["afconvert", "-f", "m4af", "-d", "aac", "-b", "64000", str(aiff), str(output_m4a)],
            check=True, timeout=60,
        )
        return True
    except Exception as e:
        print(f"Audio generation failed: {e}", file=sys.stderr)
        return False
    finally:
        txt.unlink(missing_ok=True)
        aiff.unlink(missing_ok=True)


def _xml_escape(s: str) -> str:
    return (
        s.replace("&", "&amp;")
         .replace("<", "&lt;")
         .replace(">", "&gt;")
         .replace('"', "&quot;")
    )


def build_feed_xml(episodes: list[dict]) -> str:
    items_xml = ""
    for ep in episodes:
        items_xml += f"""
  <item>
    <title>{_xml_escape(ep['title'])}</title>
    <pubDate>{ep['pub_date']}</pubDate>
    <enclosure url="{BASE_URL}/audio/{ep['filename']}" length="{ep['size']}" type="audio/x-m4a"/>
    <guid isPermaLink="false">digest-{ep['date']}</guid>
    <itunes:duration>{ep['duration']}</itunes:duration>
  </item>"""

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd"
  xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{PODCAST_TITLE}</title>
    <link>{BASE_URL}/</link>
    <atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>{PODCAST_DESC}</description>
    <language>en</language>
    <itunes:author>Steve Elliott</itunes:author>
    <itunes:explicit>no</itunes:explicit>{items_xml}
  </channel>
</rss>
"""


def load_episodes() -> list[dict]:
    if not EPISODES_JSON.exists():
        return []
    try:
        return json.loads(EPISODES_JSON.read_text())
    except (json.JSONDecodeError, OSError):
        return []


def save_episodes(episodes: list[dict]) -> None:
    EPISODES_JSON.write_text(json.dumps(episodes, indent=2))


def prune_old_audio(keep_episodes: list[dict]) -> None:
    keep = {ep["filename"] for ep in keep_episodes}
    if not AUDIO_DIR.exists():
        return
    for f in AUDIO_DIR.glob("*.m4a"):
        if f.name not in keep:
            f.unlink()
            print(f"  Pruned old audio: {f.name}")


def run() -> int:
    if not PODCAST_REPO.exists():
        print(f"podcast-feed repo not found at {PODCAST_REPO} — skipping", file=sys.stderr)
        return 0

    last_run = get_last_run()
    now = datetime.now()

    if last_run is None:
        print("First run — initialising timestamp, nothing to generate yet.")
        set_last_run(now)
        return 0

    items = find_new_summaries(last_run)
    if not items:
        print("No new summaries since last run.")
        return 0

    print(f"Found {len(items)} new summary(ies) — generating podcast episode.")

    date_slug = now.strftime("%Y-%m-%d")
    date_label = now.strftime("%B %-d")
    pub_date = now.strftime("%a, %d %b %Y %H:%M:%S +0000")
    filename = f"{date_slug}.m4a"

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    audio_path = AUDIO_DIR / filename

    text = build_episode_text(items, date_label)
    if not generate_audio(text, audio_path):
        return 1

    file_size = audio_path.stat().st_size
    duration = get_audio_duration(audio_path)

    episode = {
        "title": f"{date_label} — {len(items)} item{'s' if len(items) != 1 else ''}",
        "date": date_slug,
        "pub_date": pub_date,
        "filename": filename,
        "size": file_size,
        "duration": duration,
        "item_count": len(items),
    }

    episodes = [episode] + load_episodes()
    episodes = episodes[:FEED_MAX_EPISODES]

    prune_old_audio(episodes)
    save_episodes(episodes)
    FEED_XML.write_text(build_feed_xml(episodes), encoding="utf-8")

    print(f"  Episode: {episode['title']} ({duration}s, {file_size // 1024}KB)")
    set_last_run(now)
    return 0


if __name__ == "__main__":
    sys.exit(run())
