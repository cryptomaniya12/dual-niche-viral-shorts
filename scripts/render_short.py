#!/usr/bin/env python3
"""
Master 9:16 Viral Shorts Renderer for Jade Starlight & Holly Starlight.
Reads plan.json, builds crisp Pillow RGBA PNG overlays (@Its_sumit_srs style or couple_profile),
encodes cuts in parallel with hash-based segment caching, and muxes -14 LUFS audio.
"""
import argparse
import concurrent.futures
import hashlib
import json
import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FONT_BOLD = r'C:\Windows\Fonts\arialbd.ttf'
FONT_SERIF = r'C:\Windows\Fonts\georgiab.ttf'


def draw_stroked(draw, xy, text, font, fill=(255, 255, 255, 255), sw=9, anchor='mm'):
    x, y = xy
    draw.text((x + 3, y + 5), text, font=font, fill=(0, 0, 0, 180), anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 180))
    draw.text((x, y), text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0, 255))


def draw_pill(draw, cx, cy, lines, font, bg=(255, 255, 255, 250), fg=(15, 15, 15, 255), pad_x=46, pad_y=26, radius=36, border=None):
    if isinstance(lines, str):
        lines = [lines]
    lh_list, max_w = [], 0
    for ln in lines:
        bb = draw.textbbox((0, 0), ln, font=font)
        max_w = max(max_w, bb[2] - bb[0])
        lh_list.append(bb[3] - bb[1])
    gap = 18
    tot_h = sum(lh_list) + gap * (len(lh_list) - 1)
    x0, y0 = cx - max_w // 2 - pad_x, cy - tot_h // 2 - pad_y
    x1, y1 = cx + max_w // 2 + pad_x, cy + tot_h // 2 + pad_y
    draw.rounded_rectangle([x0 + 4, y0 + 6, x1 + 4, y1 + 6], radius=radius, fill=(0, 0, 0, 95))
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=bg, outline=border, width=3 if border else 0)
    cur_y = cy - tot_h // 2
    for ln, lh in zip(lines, lh_list):
        draw.text((cx, cur_y + lh // 2), ln, font=font, fill=fg, anchor='mm')
        cur_y += lh + gap


def draw_heart(draw, cx, cy, size=24, color=(238, 42, 85, 255)):
    pts = []
    for deg in range(0, 360, 5):
        t = math.radians(deg)
        hx = 16 * (math.sin(t) ** 3)
        hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + hx * size / 16.0, cy + hy * size / 16.0))
    draw.polygon(pts, fill=color, outline=(255, 255, 255, 235))


def draw_ring(draw, cx, cy):
    draw.ellipse([cx - 24, cy - 14, cx + 24, cy + 34], outline=(255, 215, 0, 255), width=7)
    draw.polygon(
        [(cx, cy - 34), (cx + 16, cy - 20), (cx + 9, cy - 10), (cx - 9, cy - 10), (cx - 16, cy - 20)],
        fill=(175, 240, 255, 255), outline=(255, 255, 255, 255)
    )


def draw_flag(draw, code, cx, cy, w=116, h=72):
    x0, y0 = cx - w // 2, cy - h // 2
    draw.rounded_rectangle([x0 - 3, y0 - 3, x0 + w + 3, y0 + h + 3], radius=8, fill=(0, 0, 0, 190))
    if code == 'cn':
        draw.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=8, fill=(222, 41, 16, 255))
        def star(scx, scy, ro, ri):
            return [(scx + (ro if k % 2 == 0 else ri) * math.cos(-math.pi / 2 + k * math.pi / 5),
                     scy + (ro if k % 2 == 0 else ri) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]
        draw.polygon(star(x0 + w * 0.22, y0 + h * 0.30, w * 0.13, w * 0.05), fill=(255, 222, 0, 255))
        for sx, sy in [(0.40, 0.16), (0.46, 0.28), (0.46, 0.43), (0.39, 0.54)]:
            draw.polygon(star(x0 + w * sx, y0 + h * sy, w * 0.045, w * 0.018), fill=(255, 222, 0, 255))
    elif code == 'uk':
        draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(1, 33, 105, 255))
        draw.line([(x0, y0), (x0 + w, y0 + h)], fill=(255, 255, 255, 255), width=14)
        draw.line([(x0 + w, y0), (x0, y0 + h)], fill=(255, 255, 255, 255), width=14)
        draw.line([(x0, y0), (x0 + w, y0 + h)], fill=(200, 16, 46, 255), width=6)
        draw.line([(x0 + w, y0), (x0, y0 + h)], fill=(200, 16, 46, 255), width=6)
        draw.rectangle([x0, y0 + h * 0.36, x0 + w, y0 + h * 0.64], fill=(255, 255, 255, 255))
        draw.rectangle([x0 + w * 0.40, y0, x0 + w * 0.60, y0 + h], fill=(255, 255, 255, 255))
        draw.rectangle([x0, y0 + h * 0.42, x0 + w, y0 + h * 0.58], fill=(200, 16, 46, 255))
        draw.rectangle([x0 + w * 0.44, y0, x0 + w * 0.56, y0 + h], fill=(200, 16, 46, 255))
    elif code == 'us':
        sh = h / 13.0
        for i in range(13):
            draw.rectangle([x0, y0 + i * sh, x0 + w, y0 + (i + 1) * sh], fill=(178, 34, 52, 255) if i % 2 == 0 else (255, 255, 255, 255))
        cw, ch = w * 0.44, sh * 7
        draw.rectangle([x0, y0, x0 + cw, y0 + ch], fill=(60, 59, 110, 255))
        for r in range(4):
            for c in range(5):
                sx, sy = x0 + (c + 0.6) * (cw / 5.2), y0 + (r + 0.6) * (ch / 4.2)
                draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255, 255))


def build_overlay(plan, cut, out_png):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    is_split = cut.get('mode', 'single') == 'split'
    if is_split:
        d.rectangle([0, 958, W, 962], fill=(255, 255, 255, 185))

    style = plan.get('style', 'sumit')
    f_hook = ImageFont.truetype(FONT_BOLD, 52)
    f_names = ImageFont.truetype(FONT_BOLD, 54)
    f_math = ImageFont.truetype(FONT_BOLD, 64)
    f_sub = ImageFont.truetype(FONT_BOLD, 42)
    f_serif = ImageFont.truetype(FONT_SERIF, 52)

    if cut.get('show_hook'):
        hk = plan.get('hook', {})
        lines = hk.get('lines', ['Wait for #1!'])
        draw_pill(d, W // 2, hk.get('y', 1020), lines, f_hook)
        if hk.get('sub'):
            draw_stroked(d, (W // 2, hk.get('sub_y', 1185)), hk['sub'], f_sub, fill=(255, 230, 0, 255), sw=8)
        im.save(out_png)
        return

    ov = cut.get('overlay', {})
    if style == 'sumit':
        l1 = ov.get('line1', '')
        l2 = ov.get('line2', '')
        sub = ov.get('sub', '')
        base_y = ov.get('y', 1170 if is_split else 1130)
        if l1:
            bb = d.textbbox((0, 0), l1, font=f_names)
            if (bb[2] - bb[0]) > 920 and ' & ' in l1:
                a, b = l1.split(' & ', 1)
                draw_stroked(d, (W // 2, base_y - 34), f'{a} &', f_names, fill=(255, 255, 255, 255), sw=9)
                draw_stroked(d, (W // 2, base_y + 34), b, f_names, fill=(255, 255, 255, 255), sw=9)
                math_y = base_y + 125
            else:
                draw_stroked(d, (W // 2, base_y), l1, f_names, fill=(255, 255, 255, 255), sw=9)
                math_y = base_y + 92
        else:
            math_y = base_y

        if l2:
            draw_stroked(d, (W // 2, math_y), l2, f_math, fill=(255, 230, 0, 255), sw=9)
        if sub:
            draw_stroked(d, (W // 2, math_y + 85), sub, f_sub, fill=(255, 255, 255, 255), sw=8)

    else:
        # couple_profile style (side-by-side stats, flags, badges, center pills)
        if ov.get('left_name'):
            draw_stroked(d, (265, 1040), ov['left_name'], f_names, fill=(255, 230, 0, 255), sw=8)
        if ov.get('right_name'):
            draw_stroked(d, (815, 1040), ov['right_name'], f_names, fill=(255, 230, 0, 255), sw=8)
        if ov.get('center_heart'):
            draw_heart(d, W // 2, 1040, size=22)

        if ov.get('left_flag'):
            draw_flag(d, ov['left_flag'], 265, 1140)
        if ov.get('right_flag'):
            draw_flag(d, ov['right_flag'], 815, 1140)

        for key, cx in (('left_top', 265), ('right_top', 815)):
            if ov.get(key):
                draw_stroked(d, (cx, 1145), ov[key], f_sub, fill=(255, 255, 255, 255), sw=7)
        for key, cx in (('left_bot', 265), ('right_bot', 815)):
            if ov.get(key):
                draw_stroked(d, (cx, 1220), ov[key], f_math, fill=(255, 230, 0, 255), sw=8)

        if ov.get('pill'):
            draw_pill(d, W // 2, ov.get('pill_y', 1255), ov['pill'], f_serif,
                      bg=tuple(ov.get('pill_bg', [255, 255, 255, 245])),
                      fg=tuple(ov.get('pill_fg', [18, 18, 20, 255])), pad_x=44, pad_y=22, radius=30)
        if ov.get('sub'):
            draw_stroked(d, (W // 2, ov.get('sub_y', 1365)), ov['sub'], f_sub, fill=(255, 230, 0, 255), sw=7)
        if ov.get('ring'):
            draw_ring(d, 495, 1365)
            draw_heart(d, 585, 1365, size=26)

    im.save(out_png)


def render_segment(task):
    idx, plan, cut, work = task
    key_obj = {'cut': cut, 'style': plan.get('style', 'sumit'), 'hook': plan.get('hook') if cut.get('show_hook') else None}
    h = hashlib.md5(json.dumps(key_obj, sort_keys=True).encode('utf-8')).hexdigest()[:10]
    seg_mp4 = os.path.join(work, f'seg_{idx:02d}_{h}.mp4')
    if os.path.exists(seg_mp4) and os.path.getsize(seg_mp4) > 30_000:
        return idx, seg_mp4, True

    ov_png = os.path.join(work, f'ov_{idx:02d}_{h}.png')
    build_overlay(plan, cut, ov_png)

    mode = cut.get('mode', 'single')
    out_dur = float(cut['out_dur'])

    fx_parts = []
    zoom = cut.get('zoom')
    if zoom == 'in':
        fx_parts.append(
            f"setpts=PTS-STARTPTS,scale=eval=frame:w='2*trunc(1080*(1+0.045*t/{out_dur:.3f})/2)':h=-2:flags=lanczos,"
            f"crop=1080:1920:(iw-1080)/2:(ih-1920)/2"
        )
    elif zoom == 'out':
        fx_parts.append(
            f"setpts=PTS-STARTPTS,scale=eval=frame:w='2*trunc(1080*(1+0.045*(1-t/{out_dur:.3f}))/2)':h=-2:flags=lanczos,"
            f"crop=1080:1920:(iw-1080)/2:(ih-1920)/2"
        )

    fx_parts.append("eq=contrast=1.06:saturation=1.08,unsharp=5:5:0.4:5:5:0.0")
    bf = cut.get('beat_flash')
    if bf:
        fd = 0.18 if bf is True else float(bf)
        fx_parts.append(f"eq=brightness='if(lt(t,{fd:.3f}),0.22*(1-t/{fd:.3f}),0)':eval=frame")
    polish_chain = ",".join(fx_parts)

    if mode == 'single':
        src = cut['src']
        ss = float(cut['ss'])
        sd = float(cut.get('src_dur', out_dur))
        crop_f = cut['crop']
        ratio = out_dur / sd
        pts = f"setpts={ratio:.6f}*PTS," if abs(ratio - 1.0) > 0.005 else ""
        fc = (
            f"[0:v]{crop_f},scale=1080:1920:flags=lanczos,{pts}fps=30,setsar=1,"
            f"{polish_chain}[v];"
            f"[v][1:v]overlay=0:0:format=auto,format=yuv420p[out]"
        )
        cmd = [
            'ffmpeg', '-y', '-ss', f'{ss:.3f}', '-t', f'{sd:.3f}', '-i', src,
            '-i', ov_png, '-filter_complex', fc, '-map', '[out]', '-t', f'{out_dur:.3f}',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-an', seg_mp4
        ]
    else:
        top, bot = cut['top'], cut['bot']
        sd1 = float(top.get('src_dur', out_dur))
        sd2 = float(bot.get('src_dur', out_dur))
        r1, r2 = out_dur / sd1, out_dur / sd2
        pts1 = f"setpts={r1:.6f}*PTS," if abs(r1 - 1.0) > 0.005 else ""
        pts2 = f"setpts={r2:.6f}*PTS," if abs(r2 - 1.0) > 0.005 else ""
        fc = (
            f"[0:v]{top['crop']},scale=1080:960:flags=lanczos,{pts1}fps=30,setsar=1[top];"
            f"[1:v]{bot['crop']},scale=1080:960:flags=lanczos,{pts2}fps=30,setsar=1[bot];"
            f"[top][bot]vstack=inputs=2,{polish_chain}[v];"
            f"[v][2:v]overlay=0:0:format=auto,format=yuv420p[out]"
        )
        cmd = [
            'ffmpeg', '-y',
            '-ss', f'{float(top["ss"]):.3f}', '-t', f'{sd1:.3f}', '-i', top['src'],
            '-ss', f'{float(bot["ss"]):.3f}', '-t', f'{sd2:.3f}', '-i', bot['src'],
            '-i', ov_png, '-filter_complex', fc, '-map', '[out]', '-t', f'{out_dur:.3f}',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-an', seg_mp4
        ]

    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"Segment {idx} failed:\n{r.stderr[-500:]}")
    return idx, seg_mp4, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', required=True, help='Path to plan.json')
    ap.add_argument('--work-dir', required=True, help='Build scratch directory')
    ap.add_argument('--workers', type=int, default=3)
    args = ap.parse_args()

    plan = json.load(open(args.plan, encoding='utf-8'))
    os.makedirs(args.work_dir, exist_ok=True)

    tasks = [(i, plan, cut, args.work_dir) for i, cut in enumerate(plan['cuts'])]
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        results = sorted(ex.map(render_segment, tasks), key=lambda x: x[0])

    for idx, mp4, cached in results:
        print(f"seg_{idx:02d}: {'REUSED' if cached else 'RENDERED'} -> {os.path.basename(mp4)}")

    concat_txt = os.path.join(args.work_dir, 'concat.txt')
    with open(concat_txt, 'w', encoding='utf-8') as f:
        for _, mp4, _ in results:
            f.write(f"file '{mp4}'\n")

    total_dur = sum(float(c['out_dur']) for c in plan['cuts'])
    out_mp4 = plan['output']
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)

    bgm = plan.get('bgm')
    if bgm and bgm.get('path'):
        mux_cmd = [
            'ffmpeg', '-y',
            '-f', 'concat', '-safe', '0', '-i', concat_txt,
            '-ss', f"{float(bgm.get('start', 0)):.3f}", '-t', f'{total_dur:.3f}', '-i', bgm['path'],
            '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
            '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.08,afade=t=out:st={max(0.1, total_dur - 1.0):.3f}:d=1.0",
            '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-movflags', '+faststart', '-shortest', out_mp4
        ]
    else:
        mux_cmd = [
            'ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', concat_txt,
            '-c:v', 'copy', '-an', '-movflags', '+faststart', out_mp4
        ]

    r = subprocess.run(mux_cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"Final mux failed:\n{r.stderr[-500:]}")

    probe = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate',
         '-of', 'json', out_mp4],
        capture_output=True, text=True
    )
    print("FINAL VERIFIED:", out_mp4)
    print(probe.stdout)


if __name__ == '__main__':
    main()
