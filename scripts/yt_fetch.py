#!/usr/bin/env python3
"""
Fast parallel YouTube & Bilibili search (with viral view sorting),
1-command Reference Analyzer (YouTube Shorts & public Instagram Reels),
timeout-safe 1080p clip downloader, and keyframe-seek contact-sheet generator
for Jade Starlight & Holly Starlight.
"""
import argparse
import concurrent.futures
import json
import os
import re
import subprocess
from PIL import Image, ImageDraw, ImageFont

FONT_BOLD = r'C:\Windows\Fonts\arialbd.ttf'


def _safe_slug(val):
    return re.sub(r'[^A-Za-z0-9_-]', '_', str(val))[:48]


def _normalize_url(vid_or_url, source='youtube'):
    s = str(vid_or_url).strip()
    if s.startswith('http://') or s.startswith('https://'):
        return s
    if source == 'bilibili' or s.upper().startswith('BV'):
        return f'https://www.bilibili.com/video/{s}'
    return f'https://www.youtube.com/watch?v={s}'


def search_queries(queries, per_query=6, source='youtube'):
    prefix = 'bilisearch' if source == 'bilibili' else 'ytsearch'

    def _one(q):
        if source == 'bilibili':
            cmd = ['yt-dlp', '--dump-json', '--skip-download', '--no-warnings', f'{prefix}{per_query}:{q}']
        else:
            cmd = ['yt-dlp', '--flat-playlist', '--dump-json', f'{prefix}{per_query}:{q}']
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=45)
        items = []
        for line in p.stdout.splitlines():
            try:
                d = json.loads(line)
                vid = d.get('id') or ''
                url = d.get('webpage_url') or d.get('url') or _normalize_url(vid, source=source)
                if source == 'youtube' and vid and not str(url).startswith('http'):
                    url = f'https://www.youtube.com/watch?v={vid}'
                items.append({
                    'id': vid,
                    'source': source,
                    'duration': d.get('duration'),
                    'view_count': d.get('view_count') or 0,
                    'upload_date': d.get('upload_date'),
                    'title': d.get('title'),
                    'channel': d.get('channel') or d.get('uploader'),
                    'url': url,
                })
            except Exception:
                pass
        items.sort(key=lambda x: x.get('view_count') or 0, reverse=True)
        return q, items

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for q, items in ex.map(_one, queries):
            results[q] = items
    return results


def download_one(vid_or_url, out_path, max_height=1080, section=None, timeout=120, include_audio=False, source='youtube'):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 100_000:
        return True, 'exists'
    url = _normalize_url(vid_or_url, source=source)
    if include_audio:
        fmt = (
            f'bv*[height<={max_height}][vcodec^=avc1]+ba/'
            f'bv*[height<={max_height}]+ba/b[ext=mp4]/b'
        )
    else:
        fmt = (
            f'bv*[height<={max_height}][vcodec^=avc1][ext=mp4]/'
            f'bv*[height<={max_height}]+ba/b[ext=mp4]/b'
        )
    base_cmd = ['yt-dlp', '--no-playlist', '--socket-timeout', '15', '--retries', '2', '--merge-output-format', 'mp4']
    if section:
        base_cmd += ['--download-sections', section, '--force-keyframes-at-cuts']

    for use_node in (True, False):
        cmd = list(base_cmd)
        if use_node:
            cmd += ['--js-runtimes', 'node']
        cmd += ['-f', fmt, '-o', out_path, url]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            if r.returncode == 0 and os.path.exists(out_path) and os.path.getsize(out_path) > 100_000:
                return True, 'node' if use_node else 'fallback'
        except subprocess.TimeoutExpired:
            for ext in ('', '.part', '.ytdl'):
                p = out_path + ext
                if os.path.exists(p):
                    try:
                        os.remove(p)
                    except OSError:
                        pass
            return False, f'timeout>{timeout}s'
    return False, 'failed'


def probe_video(mp4_path):
    p = subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0',
         '-show_entries', 'format=duration,size:stream=width,height,r_frame_rate', '-of', 'json', mp4_path],
        capture_output=True, text=True
    )
    info = json.loads(p.stdout)
    dur = float(info['format']['duration'])
    size = int(info['format'].get('size', 0))
    st = info['streams'][0]
    return int(st['width']), int(st['height']), dur, st.get('r_frame_rate', '30/1'), size


def detect_scene_cuts(mp4_path, threshold=0.28):
    cmd = [
        'ffmpeg', '-v', 'info', '-i', mp4_path,
        '-vf', f"select='gt(scene,{threshold})',showinfo",
        '-f', 'null', '-'
    ]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    cuts = [0.0]
    for m in re.finditer(r'pts_time:([0-9]+\.?[0-9]*)', p.stderr):
        t = round(float(m.group(1)), 2)
        if t - cuts[-1] >= 0.45:
            cuts.append(t)
    return cuts


def make_fast_contact_sheet(mp4_path, out_jpg, cols=4, rows=4, thumb_w=380):
    """Uses fast input seeking (-ss before -i) for 16 frames -> ~1-2s per video even for 4K."""
    w, h, dur, _, _ = probe_video(mp4_path)
    total = cols * rows
    margin = min(0.5, dur * 0.03)
    usable = max(0.5, dur - 2 * margin)
    tmp_frames = []
    base_tmp = out_jpg + '_tmp'
    os.makedirs(base_tmp, exist_ok=True)
    font = ImageFont.truetype(FONT_BOLD, 20) if os.path.exists(FONT_BOLD) else ImageFont.load_default()

    for idx in range(total):
        t = margin + (usable * idx / max(1, total - 1))
        fp = os.path.join(base_tmp, f'{idx:02d}.jpg')
        subprocess.run(
            ['ffmpeg', '-y', '-ss', f'{t:.2f}', '-i', mp4_path,
             '-frames:v', '1', '-vf', f'scale={thumb_w}:-2', '-q:v', '4', fp],
            capture_output=True
        )
        if os.path.exists(fp):
            im = Image.open(fp).convert('RGB')
            d = ImageDraw.Draw(im)
            mm, ss = divmod(t, 60)
            lbl = f'{int(mm):02d}:{ss:05.2f} ({t:.1f}s)'
            d.rectangle([4, 4, 190, 30], fill=(0, 0, 0))
            d.text((8, 6), lbl, font=font, fill=(255, 230, 0))
            tmp_frames.append(im)

    if not tmp_frames:
        return False, (w, h, dur)

    tw, th = tmp_frames[0].size
    pad = 4
    canvas = Image.new('RGB', (cols * (tw + pad), rows * (th + pad)), (15, 15, 15))
    for i, im in enumerate(tmp_frames):
        canvas.paste(im, ((i % cols) * (tw + pad), (i // cols) * (th + pad)))
        im.close()
    canvas.save(out_jpg, quality=88)

    for f in os.listdir(base_tmp):
        try:
            os.remove(os.path.join(base_tmp, f))
        except OSError:
            pass
    try:
        os.rmdir(base_tmp)
    except OSError:
        pass
    return True, (w, h, dur)


def analyze_reference(url, out_dir, threshold=0.28, timeout=120):
    os.makedirs(out_dir, exist_ok=True)
    ref_mp4 = os.path.join(out_dir, 'ref.mp4')
    ref_sheet = os.path.join(out_dir, 'ref_sheet.jpg')
    ok, how = download_one(url, ref_mp4, max_height=1080, timeout=timeout, include_audio=True)
    if not ok:
        return {'ok': False, 'url': url, 'info': how}

    w, h, dur, fps, size = probe_video(ref_mp4)
    cuts = detect_scene_cuts(ref_mp4, threshold=threshold)
    boundaries = cuts + [round(dur, 2)]
    cut_durations = [round(boundaries[i + 1] - boundaries[i], 2) for i in range(len(cuts)) if boundaries[i + 1] - boundaries[i] > 0.2]
    make_fast_contact_sheet(ref_mp4, ref_sheet, cols=4, rows=4, thumb_w=320)
    return {
        'ok': True,
        'how': how,
        'url': url,
        'mp4': ref_mp4,
        'sheet': ref_sheet,
        'width': w,
        'height': h,
        'fps': fps,
        'duration': round(dur, 3),
        'size_bytes': size,
        'scene_cuts': cuts,
        'cut_durations': cut_durations,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--search', nargs='+', help='Search queries')
    ap.add_argument('--source', choices=['youtube', 'bilibili'], default='youtube', help='Search backend')
    ap.add_argument('--per-query', type=int, default=6)
    ap.add_argument('--analyze-ref', help='Download & analyze any YouTube Short or public Instagram Reel URL')
    ap.add_argument('--scene-threshold', type=float, default=0.28)
    ap.add_argument('--download-manifest', help='JSON file list of {id/url, name, source?, section?, max_height?}')
    ap.add_argument('--out-dir', help='Output directory for downloads, sheets, or ref analysis')
    ap.add_argument('--sheets-only', action='store_true')
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--timeout', type=int, default=120)
    args = ap.parse_args()

    if args.search:
        res = search_queries(args.search, args.per_query, source=args.source)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    if args.analyze_ref:
        out_dir = args.out_dir or os.path.join(os.getcwd(), 'ref_analysis')
        res = analyze_reference(args.analyze_ref, out_dir, threshold=args.scene_threshold, timeout=args.timeout)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    if args.download_manifest and args.out_dir:
        raw_dir = os.path.join(args.out_dir, 'raw')
        sheet_dir = os.path.join(args.out_dir, 'sheets')
        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs(sheet_dir, exist_ok=True)
        items = json.load(open(args.download_manifest, encoding='utf-8'))

        def _job(it):
            vid_or_url = it.get('url') or it['id']
            slug = _safe_slug(it.get('id') or it.get('name', 'clip'))
            name = it.get('name', slug)
            src_kind = it.get('source', 'youtube')
            mp4 = os.path.join(raw_dir, f'{name}_{slug}.mp4')
            if not args.sheets_only:
                ok, how = download_one(
                    vid_or_url, mp4,
                    max_height=it.get('max_height', 1080),
                    section=it.get('section'),
                    timeout=args.timeout,
                    source=src_kind
                )
            else:
                ok, how = os.path.exists(mp4), 'existing'
            if not ok:
                return {'name': name, 'id': vid_or_url, 'ok': False, 'info': how}
            jpg = os.path.join(sheet_dir, f'{name}_{slug}.jpg')
            s_ok, meta = make_fast_contact_sheet(mp4, jpg)
            return {
                'name': name, 'id': vid_or_url, 'ok': s_ok, 'how': how,
                'mp4': mp4, 'sheet': jpg,
                'width': meta[0], 'height': meta[1], 'duration': round(meta[2], 2)
            }

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            out = list(ex.map(_job, items))
        print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
