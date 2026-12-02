"""Still Not Viral, ep. 1: "Just One Video".  Usage: python3 still_not_viral_01_just_one_video.py out.mp4"""
import math, sys
import stick_lib
from stick_lib import *

stick_lib.JIT = 0  # smooth lines
DUR = 23.0
f_time = ImageFont.truetype(FONT, 120 * S)
f_sub = ImageFont.truetype(FONT, 70 * S)
f_scr = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 38 * S)
f_small = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 30 * S)

FLOOR, DESK_Y = 1650, 1360
HIP = (330, 1425)
NIGHT = (34, 44, 78)
SCREEN = (58, 92, 160)

TITLES = ["How I Made $10K With Faceless Videos", "STOP Making These 5 Mistakes", "The ONLY Niche You Need",
          "Passive Income While You Sleep", "Watch This Before You Start", "I Tried It For 30 Days...",
          "The Secret Nobody Tells You", "Faceless Channel Blueprint", "Why Your Videos Get 0 Views",
          "Do THIS Before Your First Upload"]

def C(a, b, t): return tuple(int(lerp(a[i], b[i], t)) for i in range(3))
def pt(p): return (p[0] * S, p[1] * S)

def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) <= width * S: cur = test
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines

def seated(d, slump, drop, click, eyes, t):
    """Side-view seated stick figure facing right. slump/drop 0..1, eyes: 1 open .. 0 closed."""
    w = 18 * S // 2 * 2 // 2
    w = 9 * S
    hx, hy = HIP
    T, r = 150, 52
    a = lerp(0.08, 0.95, slump)                       # torso lean forward
    neck = (hx + math.sin(a) * T, hy - math.cos(a) * T)
    ha = a + drop * 0.55
    head = (neck[0] + math.sin(ha) * (r + 6), neck[1] - math.cos(ha) * (r + 6))
    sh = (hx + math.sin(a) * T * 0.82, hy - math.cos(a) * T * 0.82)
    # legs
    knee, foot = (hx + 125, hy + 5), (hx + 135, FLOOR - 8)
    d.line([pt(HIP), pt(knee), pt(foot)], fill=INK, width=w, joint="curve")
    d.line([pt(foot), pt((foot[0] + 40, foot[1]))], fill=INK, width=w)
    # torso
    d.line([pt(HIP), pt(neck)], fill=INK, width=w)
    # arm to the mouse (or flopped on desk when asleep)
    mouse = (500 + click * 4, DESK_Y - 12 - click * 6)
    hand = (lerp(mouse[0], 560, slump ** 3), lerp(mouse[1], DESK_Y - 10, slump ** 3))
    elbow = ((sh[0] + hand[0]) / 2 - 10, max(sh[1], hand[1]) + 45 - slump * 30)
    d.line([pt(sh), pt(elbow), pt(hand)], fill=INK, width=w, joint="curve")
    # head
    d.ellipse([(head[0] - r) * S, (head[1] - r) * S, (head[0] + r) * S, (head[1] + r) * S], fill=BG, outline=INK, width=w)
    ex, ey = head[0] + r * 0.45, head[1] - r * 0.12
    if eyes > 0.6:
        d.ellipse([(ex - 7) * S, (ey - 7) * S, (ex + 7) * S, (ey + 7) * S], fill=INK)
    elif eyes > 0.05:  # tired, droopy lid
        d.chord([(ex - 10) * S, (ey - 10) * S, (ex + 10) * S, (ey + 10) * S], 0, 180, fill=INK)
        d.line([((ex - 14) * S, ey * S), ((ex + 14) * S, ey * S)], fill=INK, width=5 * S)
    else:
        d.line([((ex - 12) * S, (ey + 2) * S), ((ex + 12) * S, (ey + 2) * S)], fill=INK, width=5 * S)
    # mouth: small line, opens into a yawn once
    yawn = math.sin(clamp((t - 9.6) / 1.2) * math.pi)
    mx, my = head[0] + r * 0.55, head[1] + r * 0.45
    if yawn > 0.05:
        d.ellipse([(mx - 9) * S, (my - 12 * yawn) * S, (mx + 9) * S, (my + 12 * yawn) * S], outline=INK, width=4 * S)
    else:
        d.line([((mx - 10) * S, my * S), ((mx + 8) * S, my * S)], fill=INK, width=4 * S)
    return head

def frame(t):
    img = Image.new("RGBA", (W * S, H * S), BG + (255,))
    d = ImageDraw.Draw(img)
    night = prog(t, 0, 16)
    # window with moon crossing the sky
    wx0, wy0, wx1, wy1 = 80, 650, 420, 960
    d.rectangle([wx0 * S, wy0 * S, wx1 * S, wy1 * S], fill=C((70, 86, 130), NIGHT, night), outline=INK, width=8 * S)
    for sx, sy in ((130, 700), (250, 760), (370, 690), (190, 880), (330, 850)):
        d.ellipse([(sx - 4) * S, (sy - 4) * S, (sx + 4) * S, (sy + 4) * S], fill=(240, 236, 220))
    mxm = lerp(140, 360, t / DUR); mym = 760 - math.sin(t / DUR * math.pi) * 60
    d.ellipse([(mxm - 36) * S, (mym - 36) * S, (mxm + 36) * S, (mym + 36) * S], fill=(250, 244, 220))
    d.line([pt((250, wy0)), pt((250, wy1))], fill=INK, width=6 * S)
    d.line([pt((wx0, 805)), pt((wx1, 805))], fill=INK, width=6 * S)
    # wall clock: hands spin through the night
    cx, cy, cr = 840, 760, 92
    d.ellipse([(cx - cr) * S, (cy - cr) * S, (cx + cr) * S, (cy + cr) * S], fill=(252, 250, 244), outline=INK, width=8 * S)
    for k in range(12):
        ang = k * math.pi / 6
        d.line([pt((cx + math.sin(ang) * cr * 0.78, cy - math.cos(ang) * cr * 0.78)),
                pt((cx + math.sin(ang) * cr * 0.88, cy - math.cos(ang) * cr * 0.88))], fill=INK, width=4 * S)
    hours = lerp(-2 / 60, 4.0, prog(t, 3.8, 13.2))       # 11:58 PM -> 4:00 AM
    ma, ha = hours * 2 * math.pi, hours / 12 * 2 * math.pi
    d.line([pt((cx, cy)), pt((cx + math.sin(ma) * cr * 0.75, cy - math.cos(ma) * cr * 0.75))], fill=INK, width=6 * S)
    d.line([pt((cx, cy)), pt((cx + math.sin(ha) * cr * 0.5, cy - math.cos(ha) * cr * 0.5))], fill=INK, width=9 * S)

    # monitor glow
    g = Image.new("RGBA", img.size, (120, 170, 255, 0))
    ImageDraw.Draw(g).ellipse([440 * S, 900 * S, 1100 * S, 1450 * S], fill=(120, 170, 255, int(90 * night)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(70 * S)))
    d = ImageDraw.Draw(img)

    # chair
    d.line([pt((HIP[0] - 70, HIP[1] + 25)), pt((HIP[0] + 90, HIP[1] + 25))], fill=INK, width=10 * S)
    d.line([pt((HIP[0] - 70, HIP[1] + 25)), pt((HIP[0] - 95, HIP[1] - 190))], fill=INK, width=10 * S)
    d.line([pt((HIP[0] + 10, HIP[1] + 25)), pt((HIP[0] + 10, FLOOR - 30))], fill=INK, width=8 * S)
    d.line([pt((HIP[0] - 60, FLOOR - 10)), pt((HIP[0] + 80, FLOOR - 10))], fill=INK, width=8 * S)
    # floor
    d.line([pt((40, FLOOR)), pt((1040, FLOOR))], fill=(200, 192, 180), width=4 * S)

    # guy
    slump = 0.12 * prog(t, 4, 6) + 0.38 * prog(t, 6, 13) + 0.5 * prog(t, 13.4, 14.6)
    nod = math.sin(clamp((t - 11.4) / 0.9) * math.pi) * 0.7   # a head-nod, jerks back up
    drop = max(nod, prog(t, 13.4, 14.6))
    eyes = 1 if t < 8.5 else (0.4 if t < 13.4 else 0)
    if 11.4 < t < 12.3: eyes = 0
    click = 1 if (4 < t < 13 and (t * 1.6) % 1 < 0.15) else 0
    head = seated(d, slump, drop, click, eyes, t)

    # desk
    d.line([pt((440, DESK_Y)), pt((1030, DESK_Y))], fill=INK, width=12 * S)
    d.line([pt((470, DESK_Y)), pt((470, FLOOR))], fill=INK, width=9 * S)
    d.line([pt((1000, DESK_Y)), pt((1000, FLOOR))], fill=INK, width=9 * S)
    # mouse
    d.ellipse([480 * S, (DESK_Y - 22) * S, 530 * S, (DESK_Y - 2) * S], fill=BG, outline=INK, width=5 * S)
    # coffee cups pile up
    cups = [(620, 0), (660, 0), (900, 0), (950, 0), (640, 1), (925, 1)]
    for k, (ux, lvl) in enumerate(cups):
        a = prog(t, 4.6 + k * 1.4, 4.9 + k * 1.4)
        if a <= 0: continue
        uy = DESK_Y - 6 - lvl * 62 - (1 - a) * 40
        d.polygon([pt((ux - 22, uy - 56)), pt((ux + 22, uy - 56)), pt((ux + 17, uy)), pt((ux - 17, uy))], fill=(252, 250, 244), outline=INK, width=5 * S)
        d.line([pt((ux - 20, uy - 38)), pt((ux + 20, uy - 38))], fill=ACCENT, width=6 * S)

    # monitor
    sx0, sy0, sx1, sy1 = 560, 1000, 990, 1290
    d.rectangle([(sx0 - 14) * S, (sy0 - 14) * S, (sx1 + 14) * S, (sy1 + 14) * S], fill=INK)
    d.rectangle([sx0 * S, sy0 * S, sx1 * S, sy1 * S], fill=SCREEN)
    d.line([pt((775, sy1 + 14)), pt((775, DESK_Y))], fill=INK, width=14 * S)
    d.line([pt((715, DESK_Y - 4)), pt((835, DESK_Y - 4))], fill=INK, width=10 * S)
    if t < 13.4:
        # titles flip faster as the night goes on
        tt = max(0, t - 1.0)
        idx = int(tt / 1.6) if tt < 4.8 else 3 + int((tt - 4.8) / 0.9)
        title = TITLES[idx % len(TITLES)]
        d.rectangle([(sx0 + 30) * S, (sy0 + 26) * S, (sx0 + 170) * S, (sy0 + 116) * S], fill=(232, 72, 60))
        d.polygon([pt((sx0 + 85, sy0 + 48)), pt((sx0 + 85, sy0 + 94)), pt((sx0 + 125, sy0 + 71))], fill=(255, 255, 255))
        yy = sy0 + 22
        for ln in wrap(d, title, f_scr, 235)[:4]:
            d.text(((sx0 + 186) * S, yy * S), ln, font=f_scr, fill=(255, 255, 255)); yy += 44
        frac = (tt % 0.9) / 0.9 if tt >= 4.8 else (tt % 1.6) / 1.6
        d.rectangle([(sx0 + 30) * S, (sy1 - 40) * S, (sx1 - 30) * S, (sy1 - 30) * S], fill=(90, 120, 180))
        d.rectangle([(sx0 + 30) * S, (sy1 - 40) * S, (sx0 + 30 + (sx1 - sx0 - 60) * frac) * S, (sy1 - 30) * S], fill=(232, 72, 60))
    else:
        n = 3 - int(clamp((t - 14.0) / 1.0) * 3)
        msg = "Up next in " + (str(n) if n > 0 else "...")
        bw = d.textlength(msg, font=f_scr)
        d.text((((sx0 + sx1) / 2) * S - bw / 2, (sy0 + 110) * S), msg, font=f_scr, fill=(255, 255, 255))
        sub = TITLES[(int(t * 0.7)) % len(TITLES)]
        for k, ln in enumerate(wrap(d, sub, f_small, 380)[:2]):
            bw = d.textlength(ln, font=f_small)
            d.text((((sx0 + sx1) / 2) * S - bw / 2, (sy0 + 170 + k * 38) * S), ln, font=f_small, fill=(200, 215, 245))

    # Zzz
    if t > 14.6:
        for k in range(3):
            ph = ((t - 14.6) * 0.6 + k / 3) % 1
            zf = ImageFont.truetype(FONT, int((34 + 22 * ph) * S))
            L = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(L).text(((head[0] - 10 - ph * 60) * S, (head[1] - 80 - ph * 170) * S), "Z", font=zf,
                                   fill=ACCENT + (int(255 * math.sin(ph * math.pi)),))
            img.alpha_composite(L)

    # captions
    text_block(img, [("11:58 PM", 0.2)], 0.2, 4.0, t, f_time, 250, colors=[ACCENT])
    text_block(img, [("\"Just one video,", 0.6), ("then bed.\"", 0.6)], 0.2, 4.0, t, f_sub, 420)
    beats = [("12:47 AM", "\"Okay, one more.\""), ("1:32 AM", "\"This one's important.\""),
             ("2:20 AM", "\"Wait, this is good.\""), ("3:15 AM", "\"Last one. For real.\"")]
    for k, (tm, line) in enumerate(beats):
        a0 = 4.2 + k * 2.3
        text_block(img, [(tm, a0)], a0, a0 + 2.3, t, f_time, 250, colors=[ACCENT])
        text_block(img, [(line, a0 + 0.2)], a0, a0 + 2.3, t, f_sub, 420)
    text_block(img, [("4:00 AM", 13.6)], 13.6, 18.0, t, f_time, 250, colors=[ACCENT])
    text_block(img, [("Videos watched: 27", 18.3), ("Videos made: 0", 19.4)], 18.3, DUR + 1, t, f_sub, 300,
               colors=[INK, ACCENT])
    return img.convert("RGB").resize((W, H), Image.LANCZOS)

if __name__ == "__main__":
    stick_lib.DUR = DUR
    render(frame, sys.argv[1])
