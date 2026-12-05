# ZyoN — vanilla-style item art (re-runnable): Sigilite shard and Link Emitter Mk I-IV as hand-drawn 16x16 animated sprites
# (handheld, like vanilla tools), replacing the 3D block-model emitter of zy_model.py. Writes a 16x preview (argv[1]).
import json, os, sys
from PIL import Image
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
R = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy")
TX, MD = os.path.join(R, "textures", "item"), os.path.join(R, "models", "item")
def hx(s): s = s.lstrip("#"); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

# ------------------------------------------------------------------ Sigilite shard: violet crystal cluster, cyan memory vein
SHARD = ["................",
         "...........45...",
         "..........4532..",
         ".........45c32..",
         "........45c332..",
         ".......44c3321..",
         "......443c321...",
         "..4...43c3321...",
         ".453.443c321....",
         ".4532.4c3321.43.",
         "..4321433211.432",
         "..432143321..421",
         "...321.4321..21.",
         "...21..321...1..",
         "....1..21.......",
         "................"]
SP = {"1": "#2b1b4d", "2": "#4a2f86", "3": "#7652c4", "4": "#a585ea", "5": "#e2d2ff"}
VEIN = [(11, 3), (10, 4), (9, 5), (9, 6), (8, 7), (8, 8), (7, 9)]
def shard():
    frames = []
    for f in range(8):
        im = Image.new("RGBA", (16, 16)); px = im.load()
        for y, row in enumerate(SHARD):
            for x, ch in enumerate(row):
                if ch in SP: px[x, y] = hx(SP[ch])
        for i, p in enumerate(VEIN):                        # a pulse climbs the vein toward the tip
            d = (f - (len(VEIN) - 1 - i)) % 8
            px[p] = hx("#e6ffff") if d == 0 else hx("#8af0f8") if d in (1, 7) else hx("#3fb8cc")
        if f in (5, 6):                                     # star glint on the tip
            px[11, 1] = hx("#ffffff")
            if f == 5: px[12, 0] = (255, 255, 255, 180); px[10, 1] = (255, 255, 255, 140)
        if f in (2, 3): px[1, 8] = hx("#f4ecff")            # glints on the side crystals
        if f in (6, 7): px[14, 9] = hx("#f4ecff")
        frames.append(im)
    out = Image.new("RGBA", (16, 16 * 8))
    for i, fr in enumerate(frames): out.paste(fr, (0, 16 * i))
    out.save(os.path.join(TX, "sigilite_shard.png"))
    json.dump({"animation": {"frametime": 3}}, open(os.path.join(TX, "sigilite_shard.png.mcmeta"), "w"), indent=2)
    return frames

# ------------------------------------------------------------------ Link Emitter: diagonal wand, open ceramic ring (the "fork"), floating core
TRIM = {1: ("#d8dde4", "#a3aab5", "#6e7480"),        # iron: light, mid, dark
        2: ("#fff1a0", "#e8b737", "#9c6d16"),        # gold
        3: ("#c9fbf6", "#4ad6cf", "#1f8a8a"),        # diamond
        4: ("#8d7a98", "#4d4253", "#2a2330")}        # netherite
CER = ("#f4f6f9", "#c9cfd8", "#8a92a1")             # ceramic light, mid, dark
GRIP = ("#4b3a2a", "#2e2319")                        # dark wood / leather wrap
RING_L = [(10, 1), (11, 1), (9, 2), (8, 3), (8, 4)]  # lit side of the ring (top-left)
RING_D = [(8, 5), (9, 6), (10, 7), (11, 7), (12, 7), (13, 6), (14, 5)]
TIPS = [(12, 1), (14, 4)]                            # open toward the top-right: the two prongs
SHAFT = {8: (7, 8), 9: (6, 7), 10: (5, 6), 11: (4, 5), 12: (3, 4), 13: (2, 3), 14: (1, 2), 15: (0, 1)}
CELLS = {1: 2, 2: 3, 3: 3, 4: 4}
def emitter(n, f):
    im = Image.new("RGBA", (16, 16)); px = im.load()
    tl, tm, td = TRIM[n]
    for p in RING_L: px[p] = hx(CER[0])
    for p in RING_D: px[p] = hx(CER[1]) if p[1] < 7 else hx(CER[2])
    px[9, 6] = hx(CER[2]); px[14, 5] = hx(CER[2])
    for p in TIPS: px[p] = hx(tl)                           # prong tips: tier metal, the ring stays open between them
    # collar + Sigilite gem
    px[8, 7] = hx("#a585ea"); px[9, 7] = hx(td)
    for y, (a, b) in SHAFT.items():
        if y == 8:   c1, c2 = tl, td                       # collar
        elif y <= 12: c1, c2 = CER[1], CER[2]              # ceramic body (cells)
        elif y <= 14: c1, c2 = GRIP                         # grip
        else:        c1, c2 = tm, td                       # pommel
        px[a, y] = hx(c1); px[b, y] = hx(c2)
    for i in range(4):                                     # one cell per packet on the body
        y = 9 + i; a = SHAFT[y][0]
        on = i < CELLS[n]
        px[a, y] = hx("#5fe6f2") if on and (f + i) % 8 not in (0,) else hx("#2a8fa0") if on else hx("#3a3f4a")
    if n >= 3:                                             # crossguard
        px[5, 8] = hx(tm); px[8, 10] = hx(td)
    if n == 4:                                             # Sigilite crown on the ring
        px[11, 0] = hx("#c9a8ff"); px[15, 4] = hx("#c9a8ff"); px[7, 4] = hx("#7652c4")
    # floating core: pulses, and leaks a spark through the opening
    lvl = [0, 1, 2, 3, 3, 2, 1, 0][f]
    core = ["#2f7f99", "#49b8d0", "#7fe6f4", "#d8ffff"][lvl]
    for p in ((10, 3), (11, 3), (10, 4), (11, 4)): px[p] = hx(core)
    if lvl >= 2:
        for p in ((12, 4), (11, 5), (9, 4), (10, 2)): px[p] = (127, 230, 244, 90 if lvl == 2 else 150)
    px[10, 3] = hx("#ffffff") if lvl >= 2 else hx("#9ff4ff")
    if f in (3, 4): px[13, 2] = (180, 250, 255, 220); px[12, 3] = (180, 250, 255, 160)
    if f == 4: px[14, 1] = (180, 250, 255, 120)
    return im
def emitters():
    out = {}
    os.makedirs(os.path.join(TX, "emitter"), exist_ok=True)
    for n in range(1, 5):
        frames = [emitter(n, f) for f in range(8)]
        st = Image.new("RGBA", (16, 128))
        for i, fr in enumerate(frames): st.paste(fr, (0, 16 * i))
        st.save(os.path.join(TX, "emitter", f"mk{n}.png"))
        json.dump({"animation": {"frametime": 2}}, open(os.path.join(TX, "emitter", f"mk{n}.png.mcmeta"), "w"), indent=2)
        json.dump({"parent": "minecraft:item/handheld", "textures": {"layer0": f"zy:item/emitter/mk{n}"}},
                  open(os.path.join(MD, "emitter", f"mk{n}.json"), "w", encoding="utf-8", newline="\n"), indent=2)
        out[n] = frames
    return out

if __name__ == "__main__":
    sh = shard(); em = emitters()
    if len(sys.argv) > 1:
        Z = 16; pv = Image.new("RGBA", (6 * (16 * Z + 40) + 40, 16 * Z + 120), (34, 38, 48, 255))
        tiles = [sh[0], sh[5]] + [em[n][4] for n in range(1, 5)]
        from PIL import ImageDraw
        dr = ImageDraw.Draw(pv)
        for i, t in enumerate(tiles):
            x = 40 + i * (16 * Z + 40)
            for yy in range(16):
                for xx in range(16):
                    if (xx + yy) % 2: dr.rectangle([x + xx * Z, 40 + yy * Z, x + xx * Z + Z - 1, 40 + yy * Z + Z - 1], fill=(44, 49, 60, 255))
            pv.alpha_composite(t.resize((16 * Z, 16 * Z), Image.NEAREST), (x, 40))
            dr.text((x + 8 * Z - 30, 16 * Z + 60), ["Sigilite", "Sigilite (glint)", "Mk I", "Mk II", "Mk III", "Mk IV"][i], fill=(230, 236, 245, 255))
        pv.convert("RGB").save(sys.argv[1])
    print("art written")
