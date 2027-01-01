---
name: dual-niche-viral-shorts
description: Research viral topics, source 1080p HD clips, and assemble beat-synced 9:16 YouTube Shorts / Instagram Reels / Facebook Reels for two niches: (1) Chinese / C-Drama Stars (High Volume — Jade Starlight) and (2) US / Hollywood / Netflix Stars (High RPM Tier-1 — Holly Starlight). Use whenever the user asks for topic ideas, channel strategy, or wants to create or recreate a Short/Reel for "chinese", "cdrama", "us", "hollywood", "netflix", "instagram reel", or "viral shorts".
---

# Dual-Niche Viral Shorts & Reels Production Skill

This skill is the complete production playbook for running **Jade Starlight (C-Drama / High Volume)** and **Holly Starlight (US / Hollywood / High-RPM Tier-1)** across **YouTube Shorts, Instagram Reels, and Facebook Reels**.

---

## 1. Brand Architecture, Benchmarks & Upload Cadence

### Brand 1: Jade Starlight (Chinese / C-Drama Niche)
- **Target Audience:** India, Indonesia, Philippines, Malaysia, Vietnam, Brazil, Global C-Drama fans.
- **Competitor Benchmark (`@Its_sumit_srs` 50-video audit):**
  - **20s Couple Edits** (19–21s): 2-star chemistry edits (*Zhang Linghe & Bai Lu*, *Chen Zheyuan & Zhao Lusi*, *Pursuit of Jade*).
  - **36s Rankings & Trivia** (36–38s): *Extremely Tall & Handsome*, *Fell in Love on Set ❤️*, *Don't Need Makeup 🔥*, *Biggest Height Differences*, *Richest Actresses*, *Dramas That Broke the Internet*.
- **Top Viral Stars:** Zhang Linghe, Chen Zheyuan, Zhao Lusi, Bai Lu, Dylan Wang, Yang Yang, Xiao Zhan, Xu Kai, Liu Yuning, Lin Yi, Dilraba, Song Weilong.
- **Upload Settings & Timing (IST):** Video Language `English (United States)`, Category `Entertainment`. Upload **5:30 PM – 7:30 PM IST**.

### Brand 2: Holly Starlight (US / Hollywood / Netflix Niche)
- **Target Audience:** Tier-1 High-RPM (USA, UK, Canada, Australia).
- **Competitor Benchmarks:** `@OSSAchannel`, `@thethings`, `@fanlovechannel`, `@YourCelebFiles` (cast *Real-Life Partners*, *Real Ages*, *Before & After Fame*, *Co-star Romances*, *Net Worth*).
- **Top Viral Stars & Shows:** Robert Downey Jr., Tom Holland & Zendaya, Ryan Reynolds & Blake Lively, Chris Evans, Chris Hemsworth, Timothee Chalamet, Florence Pugh, *Avengers: Doomsday*, *Dune: Part Three*, *Stranger Things*, *Outer Banks*, *Bridgerton*, *Wednesday*.
- **Language & Units:** Natural American English only. Always use **USD (`$50M`)** and **Feet/Inches (`6'2"`)** — never `cm` or `₹`.
- **Upload Settings & Timing (IST):** Video Language `English (United States)`, Category `Entertainment`. Upload **7:30 PM – 9:30 PM IST** (USA morning) or **5:30 AM – 7:30 AM IST** (USA prime time).

### Daily Production Target (2 + 2 System)
- **2 Chinese + 2 US Shorts per day** (cross-posted to YouTube Shorts, Instagram Reels, and Facebook Reels):
  - **Slot 1:** Evergreen Ranking / Visual Glow-Up / Wealth / Trivia.
  - **Slot 2:** Couple Chemistry / Real-Life Partners / Real-Time Trending Show or Drama.
- **Part 2 / Part 3 Rule:** Any video crossing 50K–100K+ views immediately gets a Part 2 and Part 3 in the same format.

---

## 2. Unlimited Topic Ideation + 80/20 Trend-Jacking Engine

Always maintain the **80/20 Content Split**:
- **80% Evergreen Topics:** Rotate across `Rankings` (Handsome, Beautiful, Richest, Tallest), `Couples` (Fell in Love on Set, Chemistry, Age-Gap, Height Differences), `Visuals` (Without Makeup, Before & After Fame), and `Trivia` (Rich Kid vs Self-Made, Turned Down Roles, Best Friends IRL).
- **20% Real-Time Trending Topics (10x Boost):** Before pitching or building, search (`search_web` / `yt-dlp`) what is viral **this week**:
  - **C-Drama Trends:** Check **MyDramaList, WeTV, iQIYI, YOUKU** for the #1 trending drama this week; produce a Short on its lead couple or romantic scenes within **24–48 hours**, plus viral red carpet / magazine shoot edits.
  - **Hollywood / Netflix Trends:** Check **Netflix Top 10** and major theatrical releases; immediately make cast Shorts on **"Real-Life Partners"** or **"Before vs After"**. Cover **Oscars, Met Gala, Golden Globes** **"Best Dressed / Viral Moments"**.

---

## 3. Scroll-Stop Hook, `@Its_sumit_srs` Text Style & Retention Architecture

- **First 1.5–2.2 Seconds (Scroll-Stop Hook):** Open with the most recognizable star/couple in a high-chemistry or red-carpet moving clip so viewers freeze immediately.
- **White Rounded Hook Pill (`0.00s - ~2.20s` ONLY):** Place a crisp solid white rounded rectangle (`#FFFFFF`, corner radius `~38px`) centered around `y=1020` on `1080x1920` with bold black `arialbd.ttf` text (`"Chinese Actors and Leading Ladies Height Gap!"`, `"Hollywood Actors and Leading Ladies Height Gap!"`, `"Co-Stars to Fiancés?"`), plus bright yellow `"Wait for #1!"` / `"Wait for #8!"` (`#FFE600`, thick black stroke) below at `y=1185`.
- **Clean Minimal Floating Typography (`2.20s - end` — `@Its_sumit_srs` Match):**
  - **NO dark card boxes or bulky top rank bars** (unless explicitly requested).
  - Render overlays via **Python `Pillow` (`1080x1920` transparent RGBA PNGs)** composited with FFmpeg `overlay=0:0:format=auto` (avoids Windows `drawtext` escaping/emoji glitches).
  - **Line 1 (Names / Labels):** Pure White (`#FFFFFF`), `arialbd.ttf` `54–56px`, thick solid black outline (`stroke_width=9`) + soft drop shadow, centered around `y=1130` (`y=1170` on split-screens).
  - **Line 2 (Stats / Height Math):** Bright Yellow (`#FFE600`), `arialbd.ttf` `64–66px`, thick solid black outline (`stroke_width=9`), e.g. `188 - 160 = 28 cm` (Jade Starlight) or `6'5" - 5'2" = 15 in` (Holly Starlight).
  - **Custom Vector Graphics in PIL:** Draw crisp UK/USA/China flags, heart icons, and engagement rings in Pillow when needed so zero missing-glyph boxes appear.
- **Countdown Payoff:** Order rankings strictly ascending so the biggest gap/star lands at `#1` (`"#1 Biggest Height Gap!"`), and sync `#8` / `#1` payoffs directly onto the music chorus drop for 85%+ retention.
- **Comment Bait:** End titles/captions with a question (`"Who is #1 for you? 👇"` or `"Rate them 1–10!"`).

---

## 4. High-Quality Video-First Standard, Split-Screens & Multi-Stage QC Gate

- **Hard Duration & Pacing Rules:**
  - Every rendered Short MUST be **>= 20.0 seconds** (`~20.7s` for 2-star couple comparison edits with 11 cuts; `33–40s` for ascending couple countdowns with 2–3 cuts per couple).
  - **Max Cut Duration (`<= 2.5s`):** Keep every individual clip cut between `1.6s` and `2.45s` (`<= 2.5s` max per shot) for high pacing and zero viewer drop-off.
- **Video-First Rule (Images Are Absolute Last Resort):**
  - **ALWAYS prioritize real moving video clips** (official BTS, drama/movie scenes, red-carpet arrivals, variety shows like *Hello Saturday* / *Keep Running*, press interviews) so 100% of the Short is alive and dynamic.
  - Still images (`zoompan` Ken Burns) may ONLY be used as an **absolute last resort** when no clean video clip exists for a specific person/couple.
- **Subject-Centered `9:16` Cropping & Top/Bottom Split-Screens:**
  - **Standard `16:9 -> 9:16`:** Crop `608x1080` (from `1920x1080`) or `1216x2160` (from `3840x2160`) centered directly on the stars' faces/bodies, shifting `x` and `y` offsets to push corner TV/platform logos (`MangoTV`, `iQIYI`, `ET`, `Access`, `Netflix`, `Movieclips`) and bottom subtitles completely outside the frame.
  - **2.39:1 Cinemascope Black-Bar Removal:** For widescreen movie clips inside `1920x1080`, crop strictly inside the active picture (`crop=450:800:x:140` or `crop=460:818:x:130`) so zero top/bottom black bars appear.
  - **Top/Bottom Split-Screen (`1080x960 + 1080x960` `vstack`):** When two stars sit too far apart horizontally in an interview/movie shot (or to spotlight eye-contact height contrast), stack two clean `1080x960` moving clips vertically with a thin `4px` white divider (`y=958..962`) instead of slicing faces.
- **Parallel Sourcing & 2-Stage Contact-Sheet Check:**
  - Verify current-year actor facts (age, birth year, height, net worth, zodiac) via `search_web` before writing overlays.
  - Download short/medium candidate clips in parallel (`concurrent.futures.ThreadPoolExecutor`, `--js-runtimes node`, `bv*[height<=1080][ext=mp4]/b[ext=mp4]` unless 4K crop is needed) into `<artifact_dir>/scratch/<project>`.
  - **Stage A:** Generate `4x4` timestamped contact sheets of raw videos and inspect with `read_file` to find clean, subtitle-free segments.
  - **Stage B:** Extract `start / mid / end` (`0.08s / 50% / end-0.08s`) cropped `9:16` verification frames (`read_file`) BEFORE rendering to confirm zero mid-clip jump cuts, zero cropped faces, and exact left/right actor alignment.
- **High-Quality Screen-Record Fallback:** If any required clip cannot be downloaded via `yt-dlp` (e.g., `403`, stream block, or protected player), screen-record that exact moment in high quality (`1080p`, crisp framerate, fullscreen with zero player UI/cursor/watermarks) via browser + FFmpeg capture (`gdigrab`) as a fallback.
- **Post-Render Video Check & Surgical Re-Render:** Inspect the rendered MP4 end-to-end with `read_file` (`VideoOptions: ContentLayers=["frames"]`). If any single cut shows a stray sticker, cutaway, or edge crop, fix ONLY that segment (`seg_XX.mp4`) and reuse all verified clean segments before final muxing.

---

## 5. Beat-Synced Editing Pipeline (`yt-dlp` + Python/FFmpeg)

1. **Niche-Matched BGM & Beat Detection:**
   - **Jade Starlight (C-Drama Audience Favorites):** *Arash – Broken Angel*, *Ellie Goulding – Love Me Like You Do*, *Alan Walker – Faded*, *Indila – Love Story*, *Sia – Unstoppable*.
   - **Holly Starlight (US / Tier-1 Trending Songs):** *The Weeknd – Starboy / Blinding Lights*, *Sabrina Carpenter – Espresso*, *Billie Eilish – BIRDS OF A FEATHER*, *Ruth B. – Dandelions*, *Lady Gaga & Bruno Mars – Die With A Smile*.
   - Convert BGM to 22050Hz mono WAV via FFmpeg and inspect its energy profile/chorus drop in Python + `read_file` so every clip cut lands cleanly on beats and the climax (`#8` / `#1`) hits right on the musical drop (e.g., *Broken Angel* from `0.45s`, *Señorita* from `0.05s`, *Dandelions* `36.8s` with `50.1s` chorus drop, *Blinding Lights* `34.0s+`).
2. **9:16 Vertical Framing, Polish & Audio Mix (`1080x1920`, 30fps, `yuv420p`):**
   - Video filter: `scale=1080:1920:flags=lanczos,fps=30,setsar=1,eq=contrast=1.06:saturation=1.08,unsharp=5:5:0.4:5:5:0.0` followed by `overlay=0:0:format=auto` for the Pillow PNG overlay.
   - Audio mix: `loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.08,afade=t=out:st=<dur-1.0>:d=1.0` (`aac 192k`, `44100 Hz`, `-movflags +faststart`).
   - **No watermark** unless explicitly requested.
3. **Audio Strategy (Pre- vs Post-Monetization):**
   - **Pre-Monetization (Default):** Embed the beat-synced BGM directly (`1.0s` `afade=t=out` at the end) for maximum retention and virality.
   - **Post-Monetization / Zero-Claim Option:** Export a silent (`-an`) version on request so the user can attach rising `↗` sounds inside YouTube/Instagram/Facebook "Add Sound".

---

## 6. Zero-Clutter Storage, Reusable Libraries & Final Delivery Checklist

- **Wait for User Approval Before Cleanup:** **NEVER** delete `<artifact_dir>/scratch/<project>` automatically after rendering. Keep all intermediate clips/overlays/mixes until the user explicitly reviews the final MP4 and confirms they are satisfied (so quick tweaks can re-render in seconds without re-downloading). Delete scratch ONLY after user permission.
- **Reusable Clip & BGM Libraries (Backup Only):**
  - Save important clean full clips to `c:\Users\BRAJESH\Downloads\gaun ghaw\chienese vidio clip\` (C-Drama) and `c:\Users\BRAJESH\Downloads\gaun ghaw\us vidio clip\` (US/Hollywood), and copyright-free BGM tracks to `c:\Users\BRAJESH\Downloads\gaun ghaw\bgm library\`.
  - Always source **fresh clips** first for new videos to avoid YouTube Reused Content / copyright issues; use saved clips only occasionally when needed.
- **Output Paths:**
  - **Chinese / C-Drama (Jade Starlight):** `c:\Users\BRAJESH\Downloads\gaun ghaw\chiniese final vidio\<descriptive_name>.mp4`
  - **US / Hollywood / Netflix (Holly Starlight):** `c:\Users\BRAJESH\Downloads\gaun ghaw\us final vidio\<descriptive_name>.mp4`
- **Always Deliver:**
  1. Clickable `file://` link to the final MP4 (duration, resolution, size).
  2. **YouTube Shorts** Title & Description/Tags.
  3. **Instagram & Facebook Reels** Title/Caption & Hashtags.
  4. **Best Upload Time (IST)** + **Rising `↗` Audio Recommendation**.

---

## 7. Fast Reusable Toolkit Scripts (`scripts/`)

Instead of writing new Python scripts from scratch for every Short, ALWAYS run the pre-built toolkit inside `C:\Users\BRAJESH\.gemini\config\skills\dual-niche-viral-shorts\scripts\`:

1. **Check Pre-Cached BGM First (`0s` audio prep):**
   - Look in `c:\Users\BRAJESH\Downloads\gaun ghaw\bgm library\bgm_catalog.json` (`broken_angel.m4a`, `senorita.m4a`, `dandelions.m4a`, `blinding_lights.m4a`, `love_story.m4a`) before downloading audio.
2. **1-Command Reference Analyzer, Multi-Source Search & Fast Contact Sheets (`yt_fetch.py`):**
   - Analyze any **YouTube Short OR public Instagram Reel** URL (downloads `ref.mp4`, runs `ffprobe`, detects scene cut timestamps, builds `ref_sheet.jpg`):
     `python <skill>/scripts/yt_fetch.py --analyze-ref "<URL>" --out-dir <scratch>/<project>`
   - Search YouTube or Bilibili (sorted by `view_count` descending; supports `--source bilibili` with zero login for clean C-Drama BTS clips):
     `python <skill>/scripts/yt_fetch.py --search "query1" "query2" --per-query 6`
     `python <skill>/scripts/yt_fetch.py --source bilibili --search "Zhao Lusi" --per-query 6`
   - Download & auto-sheet (accepts YouTube IDs, Bilibili BV IDs, or full YouTube/Instagram/Bilibili URLs; 4 workers, 120s timeout):
     `python <skill>/scripts/yt_fetch.py --download-manifest manifest.json --out-dir <scratch>/<project> --workers 4`
3. **Write `plan.json` & Pre-Verify All `9:16` Crops (`crop_check.py`):**
   - `python <skill>/scripts/crop_check.py --plan <scratch>/<project>/plan.json --out-dir <scratch>/<project>/crop_check`
   - Inspect `verify_1.jpg` / `verify_2.jpg` with `read_file` before rendering.
4. **Render With Hash-Cached Parallel Segments (`render_short.py`):**
   - `python <skill>/scripts/render_short.py --plan <scratch>/<project>/plan.json --work-dir <scratch>/<project>/build --workers 3`
   - Supports `"style": "sumit"` (white rounded hook pill + floating white/yellow stroked text) and `"style": "couple_profile"` (flags, zodiacs, rings, side-by-side stats), `"mode": "single"` and `"mode": "split"` (1080x960 Top/Bottom `vstack`), plus optional `"zoom": "in"|"out"` (smooth 1.0->1.045 Ken Burns scale) and `"beat_flash": true` (0.18s chorus-drop light flash).
   - Re-running after editing 1–2 cuts reuses all unchanged `seg_XX_<hash>.mp4` files automatically in `<15s`.
