# SUPERSEDED by zy_art.py (2D vanilla-style sprites); kept for reference, do not run after zy_art.py.
# ZyoN — Link Emitter Mk I-IV item models (original design: white ceramic tuning fork, glowing cells, tier trim).
# Inspired by the author's mood board (white sci-fi hardware with cyan cells, ornate brass/purple relics); nothing copied.
# Writes models/item/emitter/mk1..4.json + textures/item/emitter/body_mk1..4.png and an isometric preview (argv[1]).
import json, os, sys
from PIL import Image, ImageDraw
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
R = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy")
MD, TX = os.path.join(R, "models", "item", "emitter"), os.path.join(R, "textures", "item", "emitter")
TRIM = {1: ((150, 156, 166), (206, 212, 220), (96, 100, 110)),       # iron
        2: ((214, 168, 58), (250, 220, 120), (150, 108, 30)),        # gold
        3: ((70, 200, 214), (160, 246, 250), (34, 130, 150)),        # diamond
        4: ((70, 60, 78), (150, 110, 190), (40, 34, 46))}            # netherite, violet glints
CELLS = {1: 2, 2: 3, 3: 3, 4: 4}

def texture(n):
    im = Image.new("RGBA", (16, 16)); d = ImageDraw.Draw(im)
    mid, hi, lo = TRIM[n]
    # ceramic 0..8 x 0..8: off-white panel, seam, soft edge
    d.rectangle([0, 0, 7, 7], fill=(232, 236, 240, 255)); d.rectangle([0, 0, 7, 0], fill=(250, 252, 255, 255))
    d.rectangle([0, 7, 7, 7], fill=(184, 192, 202, 255)); d.rectangle([7, 0, 7, 7], fill=(200, 206, 214, 255))
    d.line([(0, 4), (6, 4)], fill=(204, 210, 218, 255)); d.point((5, 2), fill=mid + (255,))
    # grip 8..12: dark wrap
    d.rectangle([8, 0, 11, 7], fill=(38, 43, 54, 255))
    for y in (1, 3, 5, 7): d.line([(8, y), (11, y)], fill=(58, 66, 82, 255))
    # trim 12..16: tier metal with highlight
    d.rectangle([12, 0, 15, 7], fill=mid + (255,)); d.line([(12, 0), (12, 7)], fill=hi + (255,)); d.line([(15, 0), (15, 7)], fill=lo + (255,))
    if n == 4:
        for p in ((13, 2), (14, 5)): d.point(p, fill=(190, 120, 255, 255))
    # cell slot 0..4 x 8..12: dark glass
    d.rectangle([0, 8, 3, 11], fill=(14, 20, 30, 255)); d.rectangle([1, 9, 2, 10], fill=(28, 60, 74, 255))
    # sigilite 4..8 x 8..12
    d.rectangle([4, 8, 7, 11], fill=(122, 70, 200, 255)); d.point((5, 9), fill=(200, 160, 255, 255)); d.point((6, 10), fill=(84, 44, 150, 255))
    # lit cell 8..12 x 8..12 (static glow used for the cells; the core uses the animated texture)
    d.rectangle([8, 8, 11, 11], fill=(90, 230, 255, 255)); d.rectangle([9, 9, 10, 10], fill=(220, 255, 255, 255))
    im.save(os.path.join(TX, f"body_mk{n}.png"))

UV = {"ceramic": [0, 0, 8, 8], "grip": [8, 0, 12, 8], "trim": [12, 0, 16, 8], "slot": [0, 8, 4, 12], "sigil": [4, 8, 8, 12], "cell": [8, 8, 12, 12]}
def box(f, t, part, tex="#body"):
    uv = [0, 0, 16, 16] if tex == "#core" else UV[part]
    return {"from": f, "to": t, "faces": {k: {"uv": uv, "texture": tex} for k in ("north", "south", "east", "west", "up", "down")}, "_part": part}

def elements(n):
    e = [box([7, 0, 7], [9, 6, 9], "grip"),                       # handle
         box([6.5, 0, 6.5], [9.5, 1, 9.5], "trim"),               # pommel
         box([6.5, 5.5, 6.5], [9.5, 6.5, 9.5], "trim"),           # collar
         box([5, 6.5, 6], [11, 9.5, 10], "ceramic"),              # body
         box([5.5, 9.5, 7], [10.5, 10.5, 9], "trim"),             # fork bridge
         box([5.5, 10.5, 7.25], [6.75, 15, 8.75], "ceramic"),     # left prong
         box([9.25, 10.5, 7.25], [10.5, 15, 8.75], "ceramic"),    # right prong
         box([5.5, 15, 7.25], [6.75, 16, 8.75], "trim"),          # prong tips
         box([9.25, 15, 7.25], [10.5, 16, 8.75], "trim"),
         box([7.25, 11.5, 7.25], [8.75, 13.75, 8.75], "core", "#core"),   # floating core between the prongs
         box([7.4, 7, 5.5], [8.6, 9, 6], "sigil"),                # Sigilite inlay, back
         ]
    k = CELLS[n]; w = 0.9; gap = (5.4 - k * w) / (k + 1)
    for i in range(k):                                            # one glowing cell per packet, front face
        x = 5.3 + gap + i * (w + gap)
        e.append(box([round(x, 2), 7.2, 10], [round(x + w, 2), 8.8, 10.5], "cell"))
    if n >= 3:
        e += [box([4.5, 7, 7.25], [5, 9, 8.75], "trim"), box([11, 7, 7.25], [11.5, 9, 8.75], "trim")]   # side fins
    if n == 4:
        e += [box([7.6, 13.75, 7.6], [8.4, 14.6, 8.4], "sigil")]  # crowned core
    return e

def model(n, display):
    els = elements(n)
    for x in els: x.pop("_part", None)
    return {"credit": "ZyoN", "textures": {"body": f"zy:item/emitter/body_mk{n}", "core": "zy:item/emitter/core", "particle": f"zy:item/emitter/body_mk{n}"},
            "elements": els, "gui_light": "side", "display": display}

# ------------------------------------------------------------------ isometric preview
def preview(path):
    S = 17; W, H = 4 * 300, 420
    out = Image.new("RGBA", (W, H), (24, 28, 38, 255))
    core = Image.open(os.path.join(TX, "core.png")).convert("RGBA").crop((0, 0, 16, 16))
    for n in range(1, 5):
        tex = Image.open(os.path.join(TX, f"body_mk{n}.png")).convert("RGBA")
        img = Image.new("RGBA", (300, H)); d = ImageDraw.Draw(img)
        ox, oy = 150, 345
        def P(x, y, z):  # true isometric, camera on the +x +z side
            return (ox + (x - z) * S * 0.866, oy - y * S + (x + z - 16) * S * 0.5)
        els = elements(n)
        els.sort(key=lambda b: (b["from"][0] + b["to"][0] + b["from"][2] + b["to"][2]) + 0.05 * (b["from"][1] + b["to"][1]))
        for b in els:
            (x0, y0, z0), (x1, y1, z1) = b["from"], b["to"]
            t = core if b["faces"]["up"]["texture"] == "#core" else tex.crop(tuple(UV[b["_part"]]))
            px = t.resize((1, 1), Image.BILINEAR).getpixel((0, 0))
            faces = [([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], 1.0),
                     ([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], 0.82),
                     ([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], 0.66)]
            for pts, k in faces:
                c = tuple(int(v * k) for v in px[:3]) + (255,)
                d.polygon([P(*p) for p in pts], fill=c, outline=(10, 12, 18, 255))
        out.alpha_composite(img, ((n - 1) * 300, 0))
        ImageDraw.Draw(out).text(((n - 1) * 300 + 120, 390), f"Mk {['I','II','III','IV'][n-1]}", fill=(230, 236, 245, 255))
    out.convert("RGB").save(path)

if __name__ == "__main__":
    disp = json.load(open(os.path.join(MD, "mk1.json"), encoding="utf-8"))["display"]
    for n in range(1, 5):
        texture(n)
        json.dump(model(n, disp), open(os.path.join(MD, f"mk{n}.json"), "w", encoding="utf-8", newline="\n"), indent=2)
    if len(sys.argv) > 1: preview(sys.argv[1])
    print("models written")
