"""ZyoN store visuals generator (direction A: neon sigil).
Usage: python zy_visuals.py <out_dir>"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFilter


BG = (9, 11, 24); GRID = (19, 23, 46); GRID2 = (26, 31, 62)
CYAN = (86, 224, 236); WHITE = (232, 250, 255); RED = (238, 72, 86)
VIOLET = (164, 104, 244); MAGENTA = (244, 92, 176)
VARIANTS = {'mod': CYAN, 'datapack': VIOLET, 'resourcepack': MAGENTA}

def dim(c, k): return tuple(int(v * k) for v in c)
def mix(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

# ---------- 5x7 pixel font ----------
FONT = {
'A':["01110","10001","10001","11111","10001","10001","10001"],
'B':["11110","10001","10001","11110","10001","10001","11110"],
'C':["01111","10000","10000","10000","10000","10000","01111"],
'D':["11110","10001","10001","10001","10001","10001","11110"],
'E':["11111","10000","10000","11110","10000","10000","11111"],
'F':["11111","10000","10000","11110","10000","10000","10000"],
'G':["01111","10000","10000","10011","10001","10001","01111"],
'H':["10001","10001","10001","11111","10001","10001","10001"],
'I':["11111","00100","00100","00100","00100","00100","11111"],
'K':["10001","10010","10100","11000","10100","10010","10001"],
'L':["10000","10000","10000","10000","10000","10000","11111"],
'M':["10001","11011","10101","10101","10001","10001","10001"],
'N':["10001","11001","10101","10011","10001","10001","10001"],
'O':["01110","10001","10001","10001","10001","10001","01110"],
'P':["11110","10001","10001","11110","10000","10000","10000"],
'R':["11110","10001","10001","11110","10100","10010","10001"],
'S':["01111","10000","10000","01110","00001","00001","11110"],
'T':["11111","00100","00100","00100","00100","00100","00100"],
'U':["10001","10001","10001","10001","10001","10001","01110"],
'V':["10001","10001","10001","10001","10001","01010","00100"],
'W':["10001","10001","10001","10101","10101","10101","01010"],
'Y':["10001","10001","01010","00100","00100","00100","00100"],
'Z':["11111","00001","00010","00100","01000","10000","11111"],
'o':["00000","00000","01110","10001","10001","10001","01110"],
'1':["00100","01100","00100","00100","00100","00100","01110"],
'2':["01110","10001","00001","00010","00100","01000","11111"],
'.':["00000","00000","00000","00000","00000","00000","00100"],
'·':["00000","00000","00000","00100","00000","00000","00000"],
':':["00000","00100","00000","00000","00000","00100","00000"],
'-':["00000","00000","00000","01110","00000","00000","00000"],
'+':["00000","00100","00100","11111","00100","00100","00000"],
'/':["00001","00010","00010","00100","01000","01000","10000"],
'J':["00111","00010","00010","00010","00010","10010","01100"],
'Q':["01110","10001","10001","10001","10101","10010","01101"],
'X':["10001","10001","01010","00100","01010","10001","10001"],
'0':["01110","10011","10101","10101","10101","11001","01110"],
'3':["11110","00001","00001","01110","00001","00001","11110"],
'4':["00010","00110","01010","10010","11111","00010","00010"],
'5':["11111","10000","11110","00001","00001","10001","01110"],
'6':["01110","10000","10000","11110","10001","10001","01110"],
'7':["11111","00001","00010","00100","01000","01000","01000"],
'8':["01110","10001","10001","01110","10001","10001","01110"],
'9':["01110","10001","10001","01111","00001","00001","01110"],
',':["00000","00000","00000","00000","00000","00100","01000"],
"'":["00100","00100","00000","00000","00000","00000","00000"],
'!':["00100","00100","00100","00100","00100","00000","00100"],
'?':["01110","10001","00001","00010","00100","00000","00100"],
'%':["11001","11010","00010","00100","01000","01011","10011"],
' ':["00000"]*7,
}
ACCENT = {'É': 'E'}
for _k, _v in ACCENT.items(): FONT[_k] = FONT[_v]
def text_w(s, sc, gap=1): return sum((len(FONT[c][0]) + gap) * sc for c in s) - gap * sc
def draw_text(d, x, y, s, sc, col, gap=1, shadow=None):
    for c in s:
        g = FONT[c]
        if c in ACCENT:  # acute accent above the glyph
            for ax, ay in ((3, -2), (2, -1)):
                d.rectangle([x+ax*sc, y+ay*sc, x+ax*sc+sc-1, y+ay*sc+sc-1], fill=col)
        for j, row in enumerate(g):
            for i, b in enumerate(row):
                if b == '1':
                    if shadow:
                        d.rectangle([x+i*sc+sc//2, y+j*sc+sc//2, x+i*sc+sc+sc//2-1, y+j*sc+sc+sc//2-1], fill=shadow)
                    d.rectangle([x+i*sc, y+j*sc, x+i*sc+sc-1, y+j*sc+sc-1], fill=col)
        x += (len(g[0]) + gap) * sc
def draw_text_grad(img, x, y, s, sc, c1, c2, gap=1, shadow=None):
    """horizontal gradient text, drawn per glyph"""
    d = ImageDraw.Draw(img); total = text_w(s, sc, gap); cx = x
    for c in s:
        w = len(FONT[c][0]) * sc
        t = (cx - x + w / 2) / max(total, 1)
        draw_text(d, cx, y, c, sc, mix(c1, c2, t), gap, shadow)
        cx += (len(FONT[c][0]) + gap) * sc

def glow(img, radius, strength):
    g = img.filter(ImageFilter.GaussianBlur(radius))
    from PIL import ImageChops
    return ImageChops.add(img, Image.eval(g, lambda v: int(v * strength)))

def grid(d, w, h, step, col):
    for i in range(0, w, step): d.line([(i, 0), (i, h)], fill=col)
    for j in range(0, h, step): d.line([(0, j), (w, j)], fill=col)

def hexpts(cx, cy, r, rot=90):
    return [(cx + r*math.cos(math.radians(rot+60*k)), cy + r*math.sin(math.radians(rot+60*k))) for k in range(6)]

# ---------- sigil (drawn on a 64px canvas, scaled up nearest) ----------
def sigil(accent, phase=0.0, size=64, bg=True):
    """phase in [0,1): animation (pulses along links, core breath, ring spin)."""
    im = Image.new('RGB', (size, size), BG if bg else (0, 0, 0))
    d = ImageDraw.Draw(im)
    if bg: grid(d, size, size, 8, GRID)
    cx, cy = size/2, size/2 + 1
    R = size * 0.42
    # rotating dashed outer ring
    n = 24
    for k in range(n):
        if k % 2: continue
        a0 = 360*k/n + phase*360/n*2
        d.arc([cx-R-3, cy-R-3, cx+R+3, cy+R+3], a0, a0+360/n*0.9, fill=dim(accent, .55))
    # hex frame
    d.polygon(hexpts(cx, cy, R), outline=accent)
    d.polygon(hexpts(cx, cy, R-2), outline=dim(accent, .45))
    nodes = [hexpts(cx, cy, R*0.7)[k] for k in (0, 2, 4)]
    nodes = [(round(x), round(y)) for x, y in nodes]
    for nx, ny in nodes:
        d.line([(cx, cy), (nx, ny)], fill=dim(CYAN, .8), width=2)
    # pulses travelling outward
    for i, (nx, ny) in enumerate(nodes):
        t = (phase + i/3) % 1.0
        px, py = cx + (nx-cx)*t, cy + (ny-cy)*t
        d.rectangle([px-1, py-1, px+1, py+1], fill=WHITE)
    for i, (nx, ny) in enumerate(nodes):
        hit = ((phase + i/3) % 1.0) > 0.85
        ring = WHITE if hit else RED
        d.ellipse([nx-5, ny-5, nx+5, ny+5], fill=BG, outline=ring, width=2)
        d.rectangle([nx-1, ny-1, nx+1, ny+1], fill=WHITE)
    br = 0.5 + 0.5*math.sin(phase*2*math.pi)
    r = 7 + round(br)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=CYAN)
    d.ellipse([cx-4, cy-4, cx+4, cy+4], fill=WHITE)
    return im

def icon(accent, phase=0.0, out=512):
    im = sigil(accent, phase).resize((out, out), Image.NEAREST)
    return glow(im, out/64*3, 0.45)

FRAMES = 24
def save_gif(frames, path, ms=60):
    pal = [f.convert('P', palette=Image.ADAPTIVE, colors=128) for f in frames]
    pal[0].save(path, save_all=True, append_images=pal[1:], duration=ms, loop=0, optimize=True, disposal=1)

def main(OUT):
    os.makedirs(OUT, exist_ok=True)
    for name, col in VARIANTS.items():
        icon(col, 0.1).save(f'{OUT}/icon_{name}.png')
        icon(col, 0.1, 128).save(f'{OUT}/pack_{name}.png')
        save_gif([icon(col, i/FRAMES, 256) for i in range(FRAMES)], f'{OUT}/icon_{name}.gif')

    # ---------- CurseForge logo 400x400 (mod colour) ----------
    save_gif([icon(CYAN, i/FRAMES, 400) for i in range(FRAMES)], f'{OUT}/curseforge_logo.gif')
    icon(CYAN, 0.1, 400).save(f'{OUT}/curseforge_logo_static.png')

    # ---------- banner 800x300 animated ----------
    import random
    rng = random.Random(28)
    W, H = 800, 300
    NODES = [(70, 230), (150, 262), (260, 240), (360, 270), (470, 245), (575, 268), (680, 236), (750, 262),
             (45, 70), (755, 60)]
    LINKS = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(0,8),(7,9)]
    STARS = [(rng.randrange(W), rng.randrange(H), rng.random()) for _ in range(70)]
    def banner(phase):
        im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
        grid(d, W, H, 25, GRID)
        for sx, sy, sp in STARS:
            b = 0.3 + 0.7*abs(math.sin((phase+sp)*math.pi*2))
            d.point((sx, sy), fill=dim(VIOLET, b*.7))
        # links + travelling pulses
        for li, (a, b) in enumerate(LINKS):
            (x1, y1), (x2, y2) = NODES[a], NODES[b]
            d.line([(x1, y1), (x2, y2)], fill=dim(CYAN, .45), width=2)
            t = (phase*2 + li*0.17) % 1.0
            px, py = x1+(x2-x1)*t, y1+(y2-y1)*t
            d.rectangle([px-2, py-2, px+2, py+2], fill=WHITE)
        for ni, (x, y) in enumerate(NODES):
            c = RED if ni % 2 else VIOLET
            s = 0.5+0.5*math.sin((phase + ni*0.13)*2*math.pi)
            r = 9 + round(2*s)
            d.ellipse([x-r, y-r, x+r, y+r], outline=c, width=3)
            d.rectangle([x-3, y-3, x+3, y+3], fill=CYAN)
        # title
        sc = 15; t = 'ZYON'
        tw = text_w(t, sc, 2); tx = (W - tw)//2; ty = 32
        draw_text_grad(im, tx, ty, t, sc, CYAN, VIOLET, 2, shadow=(30, 18, 60))
        sub = 'SEAL THE LIVING · ROUTE THEIR LIFE'
        ss = 3; sw = text_w(sub, ss); draw_text(d, (W-sw)//2, 155, sub, ss, WHITE)
        tag = 'AN ORIGINS ADDON · NEOFORGE 1.21.1'
        ts = 2; tw2 = text_w(tag, ts); draw_text(d, (W-tw2)//2, 186, tag, ts, dim(CYAN, .8))
        im = glow(im, 4, 0.5)
        return im
    save_gif([banner(i/FRAMES) for i in range(FRAMES)], f'{OUT}/banner.gif', 70)
    banner(0.1).save(f'{OUT}/banner_static.png')

    # ---------- section headers 800x64 ----------
    HEADERS = {'origin': 'THE ORIGIN', 'play': 'HOW IT PLAYS', 'price': 'THE PRICE',
               'multi': 'MULTIPLAYER', 'install': 'INSTALL', 'gallery': 'IN GAME', 'req': 'REQUIREMENTS',
               'what': 'WHAT IT IS', 'compat': 'COMPATIBILITY',
               'fr_origin': "L'ORIGINE", 'fr_play': 'COMMENT ON JOUE', 'fr_price': 'LE PRIX', 'fr_multi': 'MULTIJOUEUR',
               'fr_req': 'PRÉREQUIS', 'fr_install': 'INSTALLATION'}
    for key, label in HEADERS.items():
        im = Image.new('RGB', (800, 64), BG); d = ImageDraw.Draw(im)
        grid(d, 800, 64, 16, GRID)
        sc = 4; w = text_w(label, sc); x = (800 - w)//2; y = (64 - 7*sc)//2
        d.line([(40, 32), (x-40, 32)], fill=dim(CYAN, .6), width=2)
        d.line([(x+w+40, 32), (760, 32)], fill=dim(VIOLET, .6), width=2)
        for px, c in ((x-28, CYAN), (x+w+28, VIOLET)):
            d.polygon(hexpts(px, 32, 9), outline=c); d.rectangle([px-2, 30, px+2, 34], fill=WHITE)
        draw_text_grad(im, x, y, label, sc, CYAN, VIOLET)
        glow(im, 3, 0.4).save(f'{OUT}/header_{key}.png')
    print('done', sorted(os.listdir(OUT)))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'out')
