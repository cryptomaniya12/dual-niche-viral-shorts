# Dual-Niche Viral Shorts Skill (Jade Starlight & Holly Starlight)

Reusable AI agent skill and Python/FFmpeg production toolkit for creating beat-synced `1080x1920` (9:16) YouTube Shorts, Instagram Reels, and Facebook Reels for:
- **Jade Starlight** (Chinese / C-Drama stars & couples)
- **Holly Starlight** (US / Hollywood / Netflix stars & couples)

## Structure
- `SKILL.md` — Full production playbook, `@Its_sumit_srs` minimal text style rules, multi-stage QC gates, and upload checklist.
- `scripts/yt_fetch.py` — 1-command Reference Analyzer (`--analyze-ref` for YouTube Shorts & public Instagram Reels with auto scene-cut detection), parallel YouTube + Bilibili (`--source bilibili`) search sorted by viral views, timeout-safe `1080p` downloader, and fast `4x4` contact-sheet generator.
- `scripts/crop_check.py` — Pre-render `9:16` verification grid generator (`start / mid / end` frames of every cut in `plan.json`).
- `scripts/render_short.py` — Master Pillow + FFmpeg renderer with `sumit` & `couple_profile` text styles, `1080x960` Top/Bottom split-screens, optional smooth `zoom` (`in`/`out`) & `beat_flash` transitions, hash-cached parallel segment encoding, and `-14 LUFS` audio normalization.

## Requirements
- Python 3.10+ with `Pillow` (`pip install pillow`)
- `ffmpeg` & `ffprobe` on PATH
- `yt-dlp` on PATH + `node` (for `--js-runtimes node`)

## Pushing to GitHub
```bash
cd "C:\Users\BRAJESH\.gemini\config\skills\dual-niche-viral-shorts"
git init
git add .
git commit -m "Initial dual-niche-viral-shorts skill and toolkit"
git branch -M main
git remote add origin https://github.com/<your-username>/dual-niche-viral-shorts.git
git push -u origin main
```
