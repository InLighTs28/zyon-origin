# ZyoN — sci-fi notification plate drawn behind the top-centre messages (Apoli text bar: centred, y = 24).
# 3-part plate (angled left cap / stretched middle / right cap with node), sized per message, opening wipe,
# travelling scan line, fade-out, colour by category. Re-runnable.
import json, os, re
from PIL import Image

INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy")
R = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy")
TEX = os.path.join(R, "textures", "gui", "hud", "plate"); os.makedirs(TEX, exist_ok=True)
SP = os.path.dirname(os.path.abspath(__file__))
WID = json.load(open(os.path.join(SP, "term_widths.json"), encoding="utf-8"))
en = json.load(open(os.path.join(R, "lang", "en_us.json"), encoding="utf-8"))
fr = json.load(open(os.path.join(R, "lang", "fr_fr.json"), encoding="utf-8"))
def tw(s): return sum(WID.get(c, 6) for c in re.sub(r"§.", "", s))
LCAP, RCAP, SPC = "\ue300", "\ue301", " "
ICONS = {"\ue302": 0, "\ue303": 1, "\ue304": 2, "\ue305": 3, "\ue306": 4}   # alert, warn, info, net, ok

# ------------------------------------------------------------------ text.json: drop the old bracket caps, measure
tp = os.path.join(D, "powers", "hud", "text.json"); tj = json.load(open(tp, encoding="utf-8"))
bar = [a for a in tj["entity_action"]["actions"] if a.get("bar") == "top_center"][0]
notes = {}
for e in bar["text"]:
    t = e["text"]
    if not (isinstance(t, dict) and t.get("extra")): continue
    ex = t["extra"]
    icon = next((x for x in ex if isinstance(x, dict) and x.get("font") == "zy:notif" and x.get("text") in ICONS), None)
    if icon is None: continue
    inner = [x for x in ex if not (isinstance(x, dict) and x.get("font") == "zy:notif")]
    t["extra"] = [icon, {"text": SPC, "font": "zy:notif"}] + inner          # icon + space + message
    m = re.search(r'"objective": "zy\.note", "comparison": "==", "compare_to": (\d+)', json.dumps(e.get("condition", {})))
    if not m: continue
    n = int(m.group(1))
    w = 0
    for x in inner:
        k = x.get("translate"); w += max(tw(en.get(k, x.get("fallback", ""))), tw(fr.get(k, x.get("fallback", "")))) if k else tw(x.get("text", ""))
    w += 10 + 3                                                            # icon + space
    cat = ICONS[icon["text"]]
    if n not in notes or w > notes[n][0]: notes[n] = (w, cat)
json.dump(tj, open(tp, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print("notes", len(notes), "max width", max(w for w, _ in notes.values()))

# ------------------------------------------------------------------ textures (white, tinted by category)
H = 17
FILL = (52, 56, 70, 205); LINE = (255, 255, 255, 255); SOFT = (200, 210, 230, 150)
def blank(w, h=H): return Image.new("RGBA", (w, h), (0, 0, 0, 0))
# middle: 1 px column (top/bottom lines + fill)
m = blank(1); mp = m.load()
for y in range(H): mp[0, y] = LINE if y in (0, H - 1) else (SOFT if y in (2, H - 3) and False else FILL)
m.save(os.path.join(TEX, "mid.png"))
# left cap: chamfer 5 px top-left and 3 px bottom-left, thick accent on the top edge, small hollow node
l = blank(16); lp = l.load()
for y in range(H):
    for x in range(16):
        top_cut = 5 - y if y < 5 else 0
        bot_cut = y - (H - 4) if y > H - 4 else 0
        x0 = max(top_cut, bot_cut)
        if x < x0: continue
        edge = x == x0 or y in (0, H - 1)
        lp[x, y] = LINE if edge else FILL
for x in range(8, 16):
    lp[x, 1] = LINE
for y in (7, 8, 9):
    for x in (4, 5, 6):
        if not (x == 5 and y == 8): lp[x, y] = LINE
l.save(os.path.join(TEX, "left.png"))
# right cap: chamfer bottom-right with a filled wedge, ring at top-right
r = blank(16); rp = r.load()
for y in range(H):
    for x in range(16):
        bot_cut = y - (H - 7) if y > H - 7 else 0
        x1 = 15 - bot_cut
        if x > x1: continue
        edge = x == x1 or y in (0, H - 1)
        rp[x, y] = LINE if edge else FILL
for y in range(H - 6, H):          # filled wedge along the chamfer
    for x in range(16 - 7, 16):
        if x <= 15 - (y - (H - 7)) and x >= 15 - (y - (H - 7)) - 3: rp[x, y] = LINE
for (x, y) in ((10, 3), (11, 3), (12, 3), (10, 5), (12, 5), (10, 4), (12, 4), (11, 5)):
    rp[x, y] = LINE
r.save(os.path.join(TEX, "right.png"))
# accent bar (angled ends) and scan line
a = blank(24, 3); ap = a.load()
for y in range(3):
    for x in range(24):
        if y <= x <= 23 - y: ap[x, y] = LINE
a.save(os.path.join(TEX, "accent.png"))
s = blank(2); sp = s.load()
for y in range(1, H - 1): sp[0, y] = (255, 255, 255, 190); sp[1, y] = (255, 255, 255, 80)
s.save(os.path.join(TEX, "scan.png"))

# ------------------------------------------------------------------ power zy:hud/plate
PAL = {0: (1.00, 0.36, 0.36), 1: (1.00, 0.76, 0.26), 2: (0.36, 0.88, 0.92), 3: (0.68, 0.45, 0.96), 4: (0.40, 0.88, 0.45)}
RW, RT = "resource(zy:hud/plate_w)", "resource(zy:hud/plate_t)"
CAT = f"floor({RW} / 1000)"; WD = f"({RW} - 1000 * floor({RW} / 1000))"
AGE = f"floor({RT} / 100)"; MS = f"({RT} - 100 * floor({RT} / 100))"
WW = f"({WD} * min(1, ({AGE} + 1) / 5))"
STR = f"(min(1, {MS} / 6) * (0.6 + 0.4 * min(1, ({AGE} + 1) / 3)))"
def chan(i): return " + ".join(f"{PAL[k][i]} * max(0, 1 - abs({CAT} - {k}))" for k in PAL)
cond = {"type": "apoli:and", "conditions": [
    {"type": "apoli:resource", "resource": "zy:hud/view", "comparison": ">=", "compare_to": 1},
    {"type": "apoli:resource", "resource": "zy:hud/plate_t", "comparison": ">", "compare_to": 0},
    {"type": "apoli:resource", "resource": "zy:hud/plate_w", "comparison": ">", "compare_to": 0}]}
Y = 20
def ov(tex, tw_, th, x, w, y=Y, h=H, strength=STR):
    return {"texture": f"zy:textures/gui/hud/plate/{tex}.png", "draw_mode": "texture", "draw_phase": "below_hud",
            "hide_with_hud": True, "visible_in_third_person": True, "anchor": "top_center",
            "x": x, "y": y, "width": w, "height": h, "u": 0, "v": 0, "region_width": tw_, "region_height": th,
            "texture_width": tw_, "texture_height": th, "strength": strength,
            "red": chan(0), "green": chan(1), "blue": chan(2), "condition": cond}
overlays = [
    ov("mid", 1, H, 0, WW),
    ov("left", 16, H, f"-({WW}) / 2 - 8", 16),
    ov("right", 16, H, f"({WW}) / 2 + 8", 16),
    ov("accent", 24, 3, f"-({WW}) / 4", 24, y=Y - 2, h=3, strength=f"{STR} * min(1, max(0, ({WW} - 70) / 10))"),
    ov("accent", 24, 3, f"({WW}) / 4", 24, y=Y + H - 1, h=3, strength=f"{STR} * min(1, max(0, ({WW} - 70) / 10))"),
    ov("scan", 2, H, f"-({WW}) / 2 + mod({AGE} * 7, max(1, {WW}))", 2, strength=f"{STR} * 0.9 * max(0, 1 - {AGE} / 30)"),
]
def res(mx): return {"type": "apoli:resource", "min": 0, "max": mx, "start_value": 0, "hud_render": {"should_render": False}}
power = {"type": "apoli:multiple", "hidden": True, "w": res(99999), "t": res(99999), "draw": {"type": "apoli:overlay", "overlays": overlays}}
json.dump(power, open(os.path.join(D, "powers", "hud", "plate.json"), "w", encoding="utf-8", newline="\n"), indent=2)

# ------------------------------------------------------------------ functions
F = os.path.join(D, "function", "hud")
def W_(name, lines): open(os.path.join(F, name + ".mcfunction"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
W_("plate", [
    "# sci-fi plate behind top-centre notifications (generated by zy_plate.py) · every tick",
    "execute unless score @s zy.msg matches 1.. run return run function zy:hud/plate_off",
    "execute if score @s zy.con matches 1.. run return run function zy:hud/plate_off",
    "execute unless score @s zy.note = @s zy.nlast run function zy:hud/plate_new",
    "execute if score @s zy.msg > @s zy.mprev run function zy:hud/plate_new",
    "scoreboard players operation @s zy.mprev = @s zy.msg",
    "execute if score @s zy.qplw matches 0 run return run function zy:hud/plate_off",
    "execute if score @s zy.nage matches ..98 run scoreboard players add @s zy.nage 1",
    "scoreboard players operation #pt zy.tmp = @s zy.nage",
    "scoreboard players operation #pt zy.tmp *= #100 zy.tmp",
    "scoreboard players operation #pm zy.tmp = @s zy.msg",
    "execute if score #pm zy.tmp matches 100.. run scoreboard players set #pm zy.tmp 99",
    "scoreboard players operation #pt zy.tmp += #pm zy.tmp",
    "apoli:resource operation @s zy:hud/plate_t = #pt zy.tmp",
    "scoreboard players set @s zy.qplt 1"])
W_("plate_new", [
    "scoreboard players operation @s zy.nlast = @s zy.note",
    "scoreboard players set @s zy.nage 0",
    "scoreboard players set #pw zy.tmp 0",
    "function zy:hud/plate_lookup",
    "scoreboard players operation @s zy.qplw = #pw zy.tmp",
    "apoli:resource operation @s zy:hud/plate_w = #pw zy.tmp"])
W_("plate_off", [
    "execute if score @s zy.qplt matches 1 run apoli:resource set @s zy:hud/plate_t 0",
    "scoreboard players set @s zy.qplt 0",
    "scoreboard players set @s zy.mprev 0"])
W_("plate_lookup", [f"execute if score @s zy.note matches {n} run return run scoreboard players set #pw zy.tmp {cat * 1000 + min(w, 999)}"
                    for n, (w, cat) in sorted(notes.items())])

# hooks
def ensure(path, after, line):
    s = open(path, encoding="utf-8").read()
    if line in s: return
    assert after in s, (path, after); open(path, "w", encoding="utf-8", newline="\n").write(s.replace(after, after + "\n" + line, 1))
ensure(os.path.join(D, "function", "core", "tick.mcfunction"), "function zy:hud/chrono", "function zy:hud/plate")
for obj in ("zy.nlast", "zy.nage", "zy.mprev", "zy.qplw", "zy.qplt"):
    ensure(os.path.join(D, "function", "load.mcfunction"), "scoreboard objectives add zy.leave dummy", f"scoreboard objectives add {obj} dummy")
op = os.path.join(D, "origins", "zyon.json"); o = json.load(open(op, encoding="utf-8"))
if "zy:hud/plate" not in o["powers"]: o["powers"].insert(o["powers"].index("zy:hud/text"), "zy:hud/plate")
json.dump(o, open(op, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)

# preview: plates for a short and a long message
pv = Image.new("RGBA", (420, 60), (40, 46, 40, 255))
def tint(im, c):
    r_, g_, b_, a_ = im.split(); return Image.merge("RGBA", (r_.point(lambda v: int(v * c[0])), g_.point(lambda v: int(v * c[1])), b_.point(lambda v: int(v * c[2])), a_))
for i, (w, c) in enumerate(((90, PAL[0]), (300, PAL[2]))):
    cx, y = 210, 6 + i * 28
    mid = tint(m, c).resize((w, H)); pv.alpha_composite(mid, (cx - w // 2, y))
    pv.alpha_composite(tint(l, c), (cx - w // 2 - 16, y)); pv.alpha_composite(tint(r, c), (cx + w // 2, y))
    if w > 70:
        pv.alpha_composite(tint(a, c), (cx - w // 4 - 12, y - 2)); pv.alpha_composite(tint(a, c), (cx + w // 4 - 12, y + H - 1))
    pv.alpha_composite(tint(s, c), (cx - w // 2 + 30, y))
pv.resize((pv.width * 3, pv.height * 3), Image.NEAREST).save(os.path.join(SP, "plate_preview.png"))
print("ok")
