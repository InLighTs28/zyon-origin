# ZyoN — HUD render simulator (no game needed).
# Re-creates what Apoli draws for the `apoli:text` bars (same placement and scale as TextOverlayRenderer in Apoli 1.139:
# subtitle = screen centre, x2, y +5; title = centre, x4, y -10; actionbar = bottom, y H-68) with the real bitmap fonts
# (vanilla 1.21.1 + ZyoN-RP), and the `center`-anchored overlays we use around the crosshair.
# Usage from other scripts: sim = Sim(lang="fr_fr"); img = sim.frame(scores, overlays=[...]); img.save(...)
import json, os, zipfile, io
from PIL import Image, ImageDraw

INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
RP = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets")
DP = os.path.join(INST, "datapacks", "ZyoN", "data", "zy")
JAR = os.path.expanduser(r"~\curseforge\minecraft\Install\versions\1.21.1\1.21.1.jar")
GW, GH, SCALE = 640, 360, 3                      # 1920x1080, GUI scale 3


class Assets:
    def __init__(self):
        self.z = zipfile.ZipFile(JAR)
    def read(self, ns, path):
        p = os.path.join(RP, ns, *path.split("/"))
        if os.path.exists(p): return open(p, "rb").read()
        try: return self.z.read(f"assets/{ns}/{path}")
        except KeyError: return None
    def json(self, ns, path):
        b = self.read(ns, path); return json.loads(b.decode("utf-8")) if b else None
    def png(self, rid):
        ns, path = rid.split(":") if ":" in rid else ("minecraft", rid)
        b = self.read(ns, "textures/" + path); return Image.open(io.BytesIO(b)).convert("RGBA") if b else None


class Font:
    """Bitmap + space providers (enough for vanilla ascii/accented and every ZyoN font). Missing glyph = box."""
    def __init__(self, A, fid):
        self.g = {}
        ns, name = fid.split(":")
        self.load(A, ns, name)
    def load(self, A, ns, name):
        d = A.json(ns, f"font/{name}.json")
        if not d: return
        for p in d["providers"]:
            t = p["type"]
            if t == "reference":
                rns, rn = p["id"].split(":"); self.load(A, rns, rn)
            elif t == "space":
                for c, adv in p["advances"].items(): self.g.setdefault(c, ("space", adv))
            elif t == "bitmap":
                img = A.png(p["file"]); rows = p["chars"]
                cw, ch = img.width // len(rows[0]), img.height // len(rows)
                h = p.get("height", 8); asc = p["ascent"]; s = h / ch
                for r, row in enumerate(rows):
                    for c, chr_ in enumerate(row):
                        if chr_ in ("\u0000", " ") or chr_ in self.g: continue
                        cell = img.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
                        w = 0
                        for x in range(cw - 1, -1, -1):
                            if any(cell.getpixel((x, y))[3] for y in range(ch)): w = x + 1; break
                        adv = int(0.5 + w * s) + 1
                        self.g[chr_] = ("bmp", cell.crop((0, 0, max(w, 1), ch)), s, h, asc, adv)
    def glyph(self, c):
        return self.g.get(c)


class Sim:
    def __init__(self, lang="fr_fr"):
        self.A = Assets(); self.fonts = {}
        self.lang = {}
        for ns in ("minecraft", "zy", "origins"):
            for l in ("en_us", lang):
                d = self.A.json(ns, f"lang/{l}.json")
                if d: self.lang.update(d)
        self.text = json.load(open(os.path.join(DP, "powers", "hud", "text.json"), encoding="utf-8"))

    def font(self, fid):
        fid = fid or "minecraft:default"
        if ":" not in fid: fid = "minecraft:" + fid
        if fid not in self.fonts: self.fonts[fid] = Font(self.A, fid)
        return self.fonts[fid]

    # ---- Apoli condition subset used by our HUD text
    def cond(self, c, sc):
        if c is None: return True
        t = c["type"]; r = None
        if t == "apoli:and": r = all(self.cond(x, sc) for x in c["conditions"])
        elif t == "apoli:or": r = any(self.cond(x, sc) for x in c["conditions"])
        elif t in ("apoli:scoreboard", "apoli:resource"):
            k = c.get("objective") or c.get("resource")
            if k not in sc: r = False
            else:
                v, w = sc[k], c["compare_to"]
                r = {"==": v == w, ">=": v >= w, "<=": v <= w, ">": v > w, "<": v < w, "!=": v != w}[c["comparison"]]
        else: r = False
        return (not r) if c.get("inverted") else r

    # ---- flatten a text component into (char, font, colour) runs
    def flat(self, comp, font=None, col="#ffffff", out=None):
        out = [] if out is None else out
        if isinstance(comp, str): out += [(ch, font, col) for ch in comp]; return out
        if isinstance(comp, list):
            for x in comp: self.flat(x, font, col, out)
            return out
        font = comp.get("font", font); col = comp.get("color", col)
        if "text" in comp: s = comp["text"]
        elif "translate" in comp: s = self.lang.get(comp["translate"], comp.get("fallback", comp["translate"]))
        else: s = ""
        i = 0
        while i < len(s):                                   # legacy § codes
            if s[i] == "§" and i + 1 < len(s):
                code = s[i + 1]; i += 2
                if code in "0123456789abcdef": col = LEG[code]
                continue
            out.append((s[i], font, col)); i += 1
        for e in comp.get("extra", []): self.flat(e, font, col, out)
        return out

    def bar_runs(self, bar, sc):
        runs = []
        for a in self.text["entity_action"]["actions"]:
            if a.get("type") == "apoli:text" and a.get("bar") == bar:
                for e in a["text"]:
                    if self.cond(e.get("condition"), sc): self.flat(e["text"], None, "#ffffff", runs)
        return runs

    def width(self, runs):
        w = 0
        for ch, f, _ in runs:
            g = self.font(f).glyph(ch)
            w += (g[1] if g and g[0] == "space" else g[5] if g else 6)
        return w

    def draw_runs(self, layer, runs, x, y, k):
        """draw at GUI units x,y (top of line) with extra scale k; layer is a GUI*SCALE canvas"""
        S = SCALE * k
        for shadow in (True, False):
            cx = x
            for ch, f, col in runs:
                g = self.font(f).glyph(ch)
                if g is None:
                    if not shadow:
                        d = ImageDraw.Draw(layer); d.rectangle([cx * S, y * S, (cx + 5) * S - 1, (y + 8) * S - 1], outline=(255, 255, 255, 255), width=max(1, int(S / 2)))
                    cx += 6; continue
                if g[0] == "space": cx += g[1]; continue
                _, cell, s, h, asc, adv = g
                rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
                if shadow: rgb = tuple(int(v * 0.25) for v in rgb)
                gw, gh = cell.width * s, cell.height * s
                tw, th = max(1, round(gw * S)), max(1, round(gh * S))
                gl = cell.resize((tw, th), Image.NEAREST)
                tint = Image.new("RGBA", gl.size, rgb + (255,)); tint.putalpha(gl.getchannel("A"))
                off = 1 if shadow else 0
                layer.alpha_composite(tint, (round((cx + off) * S), round((y + 7 - asc + off) * S)))
                cx += adv
        return cx

    def frame(self, sc, overlays=(), bg=None, bars=("subtitle", "title", "actionbar", "top_center")):
        W, H = GW * SCALE, GH * SCALE
        img = bg.copy() if bg else background()
        for ov in overlays: ov(img)
        cross(img)
        hotbar(img, self.A)
        for b in bars:
            runs = self.bar_runs(b, sc)
            if not runs: continue
            w = self.width(runs)
            if b == "subtitle":   # translate(W/2,H/2) scale 2, drawString(-w/2, 5)
                k = 2; x0, y0 = GW / 2 / k - w / 2, GH / 2 / k + 5
            elif b == "title":
                k = 4; x0, y0 = GW / 2 / k - w / 2, GH / 2 / k - 10
            elif b == "actionbar":
                k = 1; x0, y0 = (GW - w) // 2, GH - 68
            elif b == "top_center":
                k = 1; x0, y0 = (GW - w) // 2, 24
            self.draw_runs(img, runs, x0, y0, k)
        return img


LEG = {"0": "#000000", "1": "#0000aa", "2": "#00aa00", "3": "#00aaaa", "4": "#aa0000", "5": "#aa00aa", "6": "#ffaa00", "7": "#aaaaaa",
       "8": "#555555", "9": "#5555ff", "a": "#55ff55", "b": "#55ffff", "c": "#ff5555", "d": "#ff55ff", "e": "#ffff55", "f": "#ffffff"}


def background():
    W, H = GW * SCALE, GH * SCALE
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):                                   # sky -> grass, like an overcast plain
        t = y / H
        c = (int(120 + 60 * t), int(160 + 40 * t), int(220 - 30 * t)) if t < 0.55 else (int(70 + 20 * t), int(120 + 20 * t), int(50 + 10 * t))
        d.line([(0, y), (W, y)], fill=c + (255,))
    return img


def cross(img):
    W, H = img.size; S = SCALE
    d = ImageDraw.Draw(img)
    d.rectangle([W // 2 - S // 2, H // 2 - 7 * S // 2 - S, W // 2 + S // 2, H // 2 + 7 * S // 2], fill=(230, 230, 230, 255))
    d.rectangle([W // 2 - 7 * S // 2 - S, H // 2 - S // 2, W // 2 + 7 * S // 2, H // 2 + S // 2], fill=(230, 230, 230, 255))


def hotbar(img, A):
    hb = A.png("minecraft:gui/sprites/hud/hotbar.png")
    if hb is None: return
    S = SCALE; hb = hb.resize((hb.width * S, hb.height * S), Image.NEAREST)
    img.alpha_composite(hb, ((GW * S - hb.width) // 2, GH * S - hb.height))


def overlay(tex, x, y, w, h, u=0, v=0, rw=None, rh=None, tw=None, th=None, rgb=(1, 1, 1), alpha=1.0):
    """centre-anchored Apoli overlay: top-left at (GW/2 + x - w/2, GH/2 + y - h/2)?  We use x,y as offset of the box centre."""
    def f(img):
        A = Assets(); t = A.png(tex) if isinstance(tex, str) else tex
        if t is None: return
        r = t.crop((u, v, u + (rw or t.width), v + (rh or t.height))).resize((w * SCALE, h * SCALE), Image.NEAREST)
        px = r.load()
        for yy in range(r.height):
            for xx in range(r.width):
                p = px[xx, yy]
                if p[3]: px[xx, yy] = (int(p[0] * rgb[0]), int(p[1] * rgb[1]), int(p[2] * rgb[2]), int(p[3] * alpha))
        img.alpha_composite(r, (int((GW / 2 + x - w / 2) * SCALE), int((GH / 2 + y - h / 2) * SCALE)))
    return f


def apoli_overlays(power_path, res, wt=10):
    """overlays of an apoli:multiple power, expressions evaluated with the given resource values"""
    import math, re as _re
    pj = json.load(open(power_path, encoding="utf-8"))
    env = {"floor": math.floor, "max": max, "min": min, "abs": abs, "sin": math.sin, "clamp": lambda v, a, b: max(a, min(b, v)),
           "mod": lambda a, b: a % b, "world_time": wt}
    def ev(e):
        if not isinstance(e, str): return e
        e = _re.sub(r"resource\(([a-z0-9_:/]+)\)", lambda m: repr(res.get(m.group(1), 0)), e)
        return eval(e, {"__builtins__": {}}, env)
    def ok(c):
        if c is None: return True
        if c["type"] == "apoli:and": return all(ok(x) for x in c["conditions"])
        if c["type"] == "apoli:resource":
            v, w = res.get(c["resource"], 0), c["compare_to"]
            return {"==": v == w, ">=": v >= w, "<=": v <= w, ">": v > w, "<": v < w}[c["comparison"]]
        return True
    out = []
    for k, sub in pj.items():
        if isinstance(sub, dict) and sub.get("type") == "apoli:overlay":
            for o in sub["overlays"]:
                if not ok(o.get("condition")): continue
                a = ev(o.get("strength", 1))
                if a <= 0: continue
                tex = o["texture"].replace("zy:textures/", "zy:")
                out.append(overlay(tex, ev(o["x"]), ev(o["y"]), o["width"], o["height"], 0, int(ev(o["v"])), o["region_width"], o["region_height"],
                                   rgb=(ev(o.get("red", 1)), ev(o.get("green", 1)), ev(o.get("blue", 1))), alpha=min(1, a)))
    return out
