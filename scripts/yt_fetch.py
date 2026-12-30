#!/usr/bin/env python3
"""
Fast parallel YouTube search, timeout-safe 1080p clip downloader,
and keyframe-seek contact-sheet generator for Jade Starlight & Holly Starlight.
"""
import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

FONT_BOLD = r'C:\Windows\Fonts\arialbd.ttf'


def search_queries(queries, per_query=6):
    def _one(q):
        cmd = ['yt-dlp', '--flat-playlist', '--dump-json', f'ytsearch{per_query}:{q}']
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=30)
        items = []
        for line in p.stdout.splitlines():
            try:
                d = json.loads(line)
                items.append({
                    'id': d.get('id'),
                    'duration': d.get('duration'),
                    'title': d.get('title'),
                    'channel': d.get('channel'),
                    'url': f"https://www.youtube.com/watch?v={d.get('id')}"
                })
            except Exception:
                pass
        return q, items

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for q, items in ex.map(_one, queries):
            results[q] = items
    return results


def download_one(vid_or_url, out_path, max_height=1080, section=None, timeout=120):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 150_000:
        return True, 'exists'
    url = vid_or_url if vid_or_url.startswith('http') else f'https://www.youtube.com/watch?v={vid_or_url}'
    fmt = f'bv*[height<={max_height}][vcodec^=avc1][ext=mp4]/bv*[height<={max_height}][ext=mp4]/b[ext=mp4]'
    base_cmd = ['yt-dlp', '--no-playlist', '--socket-timeout', '15', '--retries', '2']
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
            # Clean partial file if timed out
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
         '-show_entries', 'format=duration:stream=width,height', '-of', 'json', mp4_path],
        capture_output=True, text=True
    )
    info = json.loads(p.stdout)
    dur = float(info['format']['duration'])
    st = info['streams'][0]
    return int(st['width']), int(st['height']), dur


def make_fast_contact_sheet(mp4_path, out_jpg, cols=4, rows=4, thumb_w=380):
    """Uses fast input seeking (-ss before -i) for 16 frames -> ~1-2s per video even for 4K."""
    w, h, dur = probe_video(mp4_path)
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

    # Cleanup temp thumbnails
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--search', nargs='+', help='Search queries')
    ap.add_argument('--per-query', type=int, default=6)
    ap.add_argument('--download-manifest', help='JSON file list of {id, name, section?, max_height?}')
    ap.add_argument('--out-dir', help='Output directory for downloads & sheets')
    ap.add_argument('--sheets-only', action='store_true')
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--timeout', type=int, default=120)
    args = ap.parse_args()

    if args.search:
        res = search_queries(args.search, args.per_query)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    if args.download_manifest and args.out_dir:
        raw_dir = os.path.join(args.out_dir, 'raw')
        sheet_dir = os.path.join(args.out_dir, 'sheets')
        os.makedirs(raw_dir, exist_ok=True)
        os.makedirs(sheet_dir, exist_ok=True)
        items = json.load(open(args.download_manifest, encoding='utf-8'))

        def _job(it):
            vid = it['id']
            name = it.get('name', vid)
            mp4 = os.path.join(raw_dir, f'{name}_{vid}.mp4')
            if not args.sheets_only:
                ok, how = download_one(
                    vid, mp4,
                    max_height=it.get('max_height', 1080),
                    section=it.get('section'),
                    timeout=args.timeout
                )
            else:
                ok, how = os.path.exists(mp4), 'existing'
            if not ok:
                return {'name': name, 'id': vid, 'ok': False, 'info': how}
            jpg = os.path.join(sheet_dir, f'{name}_{vid}.jpg')
            s_ok, meta = make_fast_contact_sheet(mp4, jpg)
            return {
                'name': name, 'id': vid, 'ok': s_ok, 'how': how,
                'mp4': mp4, 'sheet': jpg,
                'width': meta[0], 'height': meta[1], 'duration': round(meta[2], 2)
            }

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            out = list(ex.map(_job, items))
        print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
