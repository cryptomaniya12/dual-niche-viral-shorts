#!/usr/bin/env python3
"""
Extracts start / mid / end cropped 9:16 preview frames from every cut in plan.json
into contact sheets (verify_1.jpg, verify_2.jpg, ...) BEFORE rendering.
"""
import argparse
import concurrent.futures
import json
import os
import subprocess
from PIL import Image

FONT_BOLD = r'C:\Windows\Fonts\arialbd.ttf'


def extract_one(task):
    idx, tag, src, ss, src_dur, crop_f, out_jpg = task
    vf = (
        f"{crop_f},scale=240:-2,"
        f"drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':"
        f"text='{tag}':x=6:y=6:fontsize=15:fontcolor=yellow:box=1:boxcolor=black@0.8"
    )
    subprocess.run(
        ['ffmpeg', '-y', '-ss', f'{ss:.2f}', '-i', src, '-vf', vf, '-frames:v', '1', '-q:v', '3', out_jpg],
        capture_output=True
    )
    return idx, out_jpg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', required=True, help='Path to plan.json')
    ap.add_argument('--out-dir', required=True, help='Directory for verification sheets')
    ap.add_argument('--workers', type=int, default=6)
    args = ap.parse_args()

    plan = json.load(open(args.plan, encoding='utf-8'))
    os.makedirs(args.out_dir, exist_ok=True)

    tasks = []
    idx = 0
    for ci, cut in enumerate(plan['cuts']):
        mode = cut.get('mode', 'single')
        if mode == 'single':
            sd = float(cut.get('src_dur', cut['out_dur']))
            ss = float(cut['ss'])
            for k, off in enumerate((0.08, sd * 0.5, max(0.1, sd - 0.08))):
                tag = f"c{ci:02d}_{k}"
                out_jpg = os.path.join(args.out_dir, f'{idx:03d}_{tag}.jpg')
                tasks.append((idx, tag, cut['src'], ss + off, sd, cut['crop'], out_jpg))
                idx += 1
        else:
            for side_name, side_key in (('T', 'top'), ('B', 'bot')):
                side = cut[side_key]
                sd = float(side.get('src_dur', cut['out_dur']))
                ss = float(side['ss'])
                for k, off in enumerate((0.08, sd * 0.5, max(0.1, sd - 0.08))):
                    tag = f"c{ci:02d}{side_name}_{k}"
                    out_jpg = os.path.join(args.out_dir, f'{idx:03d}_{tag}.jpg')
                    tasks.append((idx, tag, side['src'], ss + off, sd, side['crop'], out_jpg))
                    idx += 1

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        results = sorted(ex.map(extract_one, tasks), key=lambda x: x[0])

    imgs = [Image.open(p) for _, p in results if os.path.exists(p)]
    if not imgs:
        print('No verification frames generated.')
        return

    cols = 6
    per_sheet = 30
    sheet_paths = []
    for s_idx in range(0, len(imgs), per_sheet):
        chunk = imgs[s_idx:s_idx + per_sheet]
        cw = max(im.width for im in chunk)
        ch = max(im.height for im in chunk)
        rows = (len(chunk) + cols - 1) // cols
        canvas = Image.new('RGB', (cols * cw, rows * ch), (12, 12, 12))
        for j, im in enumerate(chunk):
            canvas.paste(im, ((j % cols) * cw, (j // cols) * ch))
        sp = os.path.join(args.out_dir, f'verify_{s_idx // per_sheet + 1}.jpg')
        canvas.save(sp, quality=90)
        sheet_paths.append(sp)

    for im in imgs:
        im.close()
    print(json.dumps({'frames': len(imgs), 'sheets': sheet_paths}, indent=2))


if __name__ == '__main__':
    main()
