# ZyoN — smooth, client-timed HUD animations (Apoli expression `world_time`).
# The server sends a timer once (colour/flags, end tick, length); the client draws every frame from world_time.
# Rewrites power zy:hud/chrono (+ functions) and makes zy:hud/plate time-based. Re-runnable.
import json, os

INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy")
FN = os.path.join(D, "function", "hud", "chrono")
def W(path, lines): open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
WT = "mod(world_time, 1000000)"
BLINK = f"floor(mod(world_time, 8) / 4)"

PAL = {1: (1.00, 0.75, 0.25), 2: (0.86, 0.47, 1.00), 3: (1.00, 0.35, 0.35), 4: (0.36, 0.88, 0.90), 5: (1.00, 1.00, 1.00),
       6: (0.45, 0.95, 1.00), 7: (1.00, 0.59, 0.16), 8: (1.00, 0.88, 0.35), 9: (1.00, 0.80, 0.20), 10: (1.00, 0.22, 0.22),
       11: (1.00, 0.62, 0.22), 12: (1.00, 0.25, 0.25), 13: (0.40, 1.00, 0.80), 14: (1.00, 0.72, 0.20)}
def chan(col, i): return " + ".join(f"{PAL[k][i]} * max(0, 1 - abs({col} - {k}))" for k in PAL)
def R(k): return f"resource(zy:hud/chrono_{k})"

# ---------- time-based slot (ring, tl): meta = colour*1000000 + rising*100000 + urgent_ticks
def timed(slot, steps):
    m, e, l = R(slot + "_m"), R(slot + "_e"), R(slot + "_l")
    col = f"floor({m} / 1000000)"
    rising = f"(floor({m} / 100000) - 10 * floor({m} / 1000000))"
    urg = f"({m} - 100000 * floor({m} / 100000))"
    rem = f"({e} - {WT})"
    frac = f"clamp({rem} / max(1, {l}), 0, 1)"
    frac = f"(({frac}) + {rising} * (1 - 2 * ({frac})))"
    frm = f"clamp(ceil({steps} * {frac}), 1, {steps})"
    u = f"clamp({urg} - {rem} + 1, 0, 1)"
    return col, frm, u
# ---------- second-based slots (tr, bl, br): colour*1000 + flags*100 + frame (unchanged encoding)
def legacy(slot):
    r = R(slot)
    col = f"floor({r} / 1000)"; fl = f"(floor({r} / 100) - 10 * floor({r} / 1000))"; frm = f"({r} - 100 * floor({r} / 100))"
    u = f"({fl} - 2 * floor({fl} / 2))"
    return col, frm, u

def cond(flag):
    return {"type": "apoli:and", "conditions": [
        {"type": "apoli:resource", "resource": "zy:hud/view", "comparison": ">=", "compare_to": 1},
        {"type": "apoli:resource", "resource": f"zy:hud/chrono_{flag}", "comparison": ">", "compare_to": 0}]}
def ov(tex, th, flag, col, v, strength, white=False):
    e = {"texture": f"zy:textures/gui/hud/chrono/{tex}.png", "draw_mode": "texture", "draw_phase": "below_hud",
         "hide_with_hud": True, "visible_in_third_person": False, "anchor": "center", "x": 0, "y": 0, "width": 96, "height": 96,
         "u": 0, "v": v, "region_width": 96, "region_height": 96, "texture_width": 96, "texture_height": th, "strength": strength,
         "condition": cond(flag)}
    if white: e.update({"red": 1.0, "green": 1.0, "blue": 1.0})
    else: e.update({"red": chan(col, 0), "green": chan(col, 1), "blue": chan(col, 2)})
    return e
blink = lambda u: f"(1 - 0.7 * {u} * {BLINK})"
ov_list = []
col, frm, u = timed("ring", 48)
ov_list.append(ov("ring", 96 * 49, "ring_a", col, f"{frm} * 96", blink(u)))
ov_list.append(ov("ready", 96 * 8, "ring_a", col, 0, f"max(0, 1 - abs({col} - 5))", white=True))
col, frm, u = timed("tl", 20)
ov_list.append(ov("arc_tl", 96 * 21, "tl_a", col, f"{frm} * 96", blink(u)))
for q in ("tr", "bl", "br"):
    col, frm, u = legacy(q)
    ov_list.append(ov(f"arc_{q}", 96 * 21, q, col, f"{frm} * 96", blink(u)))
def res(mx): return {"type": "apoli:resource", "min": 0, "max": mx, "start_value": 0, "hud_render": {"should_render": False}}
power = {"type": "apoli:multiple", "hidden": True}
for k in ("ring", "tl"):
    power[f"{k}_a"] = res(1); power[f"{k}_m"] = res(99999999); power[f"{k}_e"] = res(99999999); power[f"{k}_l"] = res(99999)
for k in ("tr", "bl", "br"): power[k] = res(99999)
power["draw"] = {"type": "apoli:overlay", "overlays": ov_list}
json.dump(power, open(os.path.join(D, "powers", "hud", "chrono.json"), "w", encoding="utf-8", newline="\n"), indent=2)

# ---------- functions
for f in ("push_fx", "push_ring", "push_tl", "lock", "oath", "pulse", "pcd", "ready", "charge", "ess", "all"):
    p = os.path.join(FN, f + ".mcfunction")
    if os.path.exists(p): os.remove(p)
def pick(name, score, colour, urg, length, alt=None, rising=0, extra=None, guard=None):
    L = (guard or []) + [f"execute unless score @s {score} matches 1.. run return 0",
         f"scoreboard players operation #tr zy.tmp = @s {score}",
         f"scoreboard players set #tl zy.tmp {length}"]
    if alt: L.append(f"execute if score @s {alt[0]} matches 1 run scoreboard players set #tl zy.tmp {alt[1]}")
    L.append(f"scoreboard players set #tm zy.tmp {colour * 1000000 + rising * 100000 + urg}")
    if extra: L += extra
    L.append("return 1")
    W(os.path.join(FN, f"t_{name}.mcfunction"), L)
pick("lock", "zy.lock", 3, 60, 1200, alt=("zy.a13", 600))
pick("oath", "zy.oath", 2, 40, 160)
pick("pulse", "zy.pulse", 1, 20, 100)
pick("pcd", "zy.pulsecd", 4, 0, 600, alt=("zy.a12", 400), rising=1, guard=["execute unless score @s zy.tier matches 5.. run return 0"])
pick("ready", "zy.hrdy", 5, 0, 20, rising=1)
pick("charge", "zy.charge", 6, 40, 100, alt=("zy.a11", 200),
     extra=["execute if score @s zy.cmode matches 2 run scoreboard players set #tm zy.tmp 7000040"])
pick("ess", "zy.esskeep", 8, 40, 200)
def slot_fn(slot, picks):
    L = ["scoreboard players set #tm zy.tmp 0", "scoreboard players set #tr zy.tmp 0", "scoreboard players set #tl zy.tmp 1",
         "execute unless score @s zy.view matches 1.. run return run function zy:hud/chrono/s_" + slot + "_push"]
    first = True
    for p in picks:
        L.append(("execute store result score #ok zy.tmp run " if first else "execute if score #ok zy.tmp matches 0 store result score #ok zy.tmp run ") + f"function zy:hud/chrono/t_{p}")
        first = False
    L.append(f"function zy:hud/chrono/s_{slot}_push")
    W(os.path.join(FN, f"s_{slot}.mcfunction"), L)
    # push only when the timer identity changes or its end moves by more than 1 tick
    W(os.path.join(FN, f"s_{slot}_push.mcfunction"), [
        f"execute if score #tm zy.tmp matches 0 if score @s zy.q{slot}a matches 1 run apoli:resource set @s zy:hud/chrono_{slot}_a 0",
        f"execute if score #tm zy.tmp matches 0 run return run scoreboard players set @s zy.q{slot}a 0",
        "scoreboard players operation #te zy.tmp = #gt zy.tmp",
        "scoreboard players operation #te zy.tmp += #tr zy.tmp",
        f"scoreboard players operation #td zy.tmp = #te zy.tmp",
        f"scoreboard players operation #td zy.tmp -= @s zy.q{slot}e",
        f"execute if score @s zy.q{slot}a matches 1 if score #tm zy.tmp = @s zy.q{slot}m if score #td zy.tmp matches -1..1 run return 0",
        f"scoreboard players set @s zy.q{slot}a 1",
        f"scoreboard players operation @s zy.q{slot}m = #tm zy.tmp",
        f"scoreboard players operation @s zy.q{slot}e = #te zy.tmp",
        f"apoli:resource operation @s zy:hud/chrono_{slot}_m = #tm zy.tmp",
        f"apoli:resource operation @s zy:hud/chrono_{slot}_e = #te zy.tmp",
        f"apoli:resource operation @s zy:hud/chrono_{slot}_l = #tl zy.tmp",
        f"apoli:resource set @s zy:hud/chrono_{slot}_a 1"])
slot_fn("ring", ["lock", "oath", "pulse", "pcd", "ready"])
slot_fn("tl", ["charge", "ess"])
W(os.path.join(D, "function", "hud", "chrono.mcfunction"), [
    "# ZyoN · reticle timers (generated by zy_smooth.py) · every tick between core/begin and core/end",
    "# ring + top-left arc are client-timed (sent once); the three other arcs change once per second",
    "execute if score @s zy.hpcd matches 1.. if score @s zy.pulsecd matches ..0 run function zy:hud/chrono_ready",
    "scoreboard players operation @s zy.hpcd = @s zy.pulsecd",
    "scoreboard players remove @s[scores={zy.hrdy=1..}] zy.hrdy 1",
    "execute store result score #gt zy.tmp run time query gametime",
    "scoreboard players operation #gt zy.tmp %= #1m zy.tmp",
    "function zy:hud/chrono/s_ring",
    "function zy:hud/chrono/s_tl",
    "scoreboard players set #q_tr zy.tmp 0",
    "scoreboard players set #q_bl zy.tmp 0",
    "scoreboard players set #q_br zy.tmp 0",
    "execute if score @s zy.view matches 1.. store result score #ok zy.tmp run function zy:hud/chrono/event",
    "execute if score @s zy.view matches 1.. if score #ok zy.tmp matches 1 run scoreboard players operation #q_tr zy.tmp = #ce zy.tmp",
    "execute if score @s zy.view matches 1.. store result score #ok zy.tmp run function zy:hud/chrono/drift",
    "execute if score @s zy.view matches 1.. if score #ok zy.tmp matches 1 run scoreboard players operation #q_bl zy.tmp = #ce zy.tmp",
    "execute if score @s zy.view matches 1.. store result score #ok zy.tmp run function zy:hud/chrono/integ",
    "execute if score @s zy.view matches 1.. if score #ok zy.tmp matches 1 run scoreboard players operation #q_br zy.tmp = #ce zy.tmp",
    "execute unless score @s zy.qtr = #q_tr zy.tmp run function zy:hud/chrono/push_tr",
    "execute unless score @s zy.qbl = #q_bl zy.tmp run function zy:hud/chrono/push_bl",
    "execute unless score @s zy.qbr = #q_br zy.tmp run function zy:hud/chrono/push_br"])

# ---------- notification plate: client-timed too
pp = os.path.join(D, "powers", "hud", "plate.json"); pl = json.load(open(pp, encoding="utf-8"))
RW = "resource(zy:hud/plate_w)"; RS = "resource(zy:hud/plate_s)"; RE = "resource(zy:hud/plate_e)"
CAT = f"floor({RW} / 1000)"; WD = f"({RW} - 1000 * floor({RW} / 1000))"
AGE = f"max(0, {WT} - {RS})"; REM = f"max(0, {RE} - {WT})"
WW = f"({WD} * clamp(({AGE} + 1) / 6, 0, 1))"
STR = f"(clamp({REM} / 8, 0, 1) * (0.55 + 0.45 * clamp(({AGE} + 1) / 4, 0, 1)))"
pal = {0: (1.00, 0.36, 0.36), 1: (1.00, 0.76, 0.26), 2: (0.36, 0.88, 0.92), 3: (0.68, 0.45, 0.96), 4: (0.40, 0.88, 0.45)}
ch = lambda i: " + ".join(f"{pal[k][i]} * max(0, 1 - abs({CAT} - {k}))" for k in pal)
c2 = {"type": "apoli:and", "conditions": [
    {"type": "apoli:resource", "resource": "zy:hud/view", "comparison": ">=", "compare_to": 1},
    {"type": "apoli:resource", "resource": "zy:hud/plate_a", "comparison": ">", "compare_to": 0},
    {"type": "apoli:resource", "resource": "zy:hud/plate_w", "comparison": ">", "compare_to": 0}]}
geo = {"mid": ("0", WW, STR), "left": (f"-({WW}) / 2 - 8", 16, STR), "right": (f"({WW}) / 2 + 8", 16, STR),
       "scan": (f"-({WW}) / 2 + mod({AGE} * 6, max(1, {WW}))", 2, f"{STR} * 0.9 * clamp(1 - {AGE} / 30, 0, 1)")}
acc = f"{STR} * clamp(({WW} - 70) / 10, 0, 1)"
n_acc = 0
for o in pl["draw"]["overlays"]:
    name = o["texture"].split("/")[-1][:-4]
    if name == "accent":
        o["x"] = f"-({WW}) / 4" if n_acc == 0 else f"({WW}) / 4"; o["strength"] = acc; n_acc += 1
    else:
        x, w, s = geo[name]; o["x"] = x; o["width"] = w; o["strength"] = s
    o["red"], o["green"], o["blue"] = ch(0), ch(1), ch(2); o["condition"] = c2
pl.pop("t", None)
pl["s"] = res(99999999); pl["e"] = res(99999999); pl["a"] = res(1)
json.dump(pl, open(pp, "w", encoding="utf-8", newline="\n"), indent=2)
F = os.path.join(D, "function", "hud")
W(os.path.join(F, "plate.mcfunction"), [
    "# sci-fi plate behind top-centre notifications · client-timed (start/end sent once)",
    "execute unless score @s zy.msg matches 1.. run return run function zy:hud/plate_off",
    "execute if score @s zy.con matches 1.. run return run function zy:hud/plate_off",
    "execute unless score @s zy.note = @s zy.nlast run function zy:hud/plate_new",
    "execute if score @s zy.msg > @s zy.mprev run function zy:hud/plate_new",
    "scoreboard players operation @s zy.mprev = @s zy.msg"])
W(os.path.join(F, "plate_new.mcfunction"), [
    "scoreboard players operation @s zy.nlast = @s zy.note",
    "scoreboard players set #pw zy.tmp 0",
    "function zy:hud/plate_lookup",
    "execute if score #pw zy.tmp matches 0 run return run function zy:hud/plate_off",
    "execute store result score #ps zy.tmp run time query gametime",
    "scoreboard players operation #ps zy.tmp %= #1m zy.tmp",
    "scoreboard players operation #pe zy.tmp = #ps zy.tmp",
    "scoreboard players operation #pe zy.tmp += @s zy.msg",
    "apoli:resource operation @s zy:hud/plate_w = #pw zy.tmp",
    "apoli:resource operation @s zy:hud/plate_s = #ps zy.tmp",
    "apoli:resource operation @s zy:hud/plate_e = #pe zy.tmp",
    "apoli:resource set @s zy:hud/plate_a 1",
    "scoreboard players set @s zy.qplt 1"])
W(os.path.join(F, "plate_off.mcfunction"), [
    "execute if score @s zy.qplt matches 1 run apoli:resource set @s zy:hud/plate_a 0",
    "scoreboard players set @s zy.qplt 0",
    "scoreboard players set @s zy.mprev 0",
    "scoreboard players set @s zy.nlast -1"])
# objectives + constant
lp = os.path.join(D, "function", "load.mcfunction"); s = open(lp, encoding="utf-8").read()
for obj in ("zy.qringa", "zy.qringm", "zy.qringe", "zy.qtla", "zy.qtlm", "zy.qtle"):
    if f"add {obj} " not in s: s = s.replace("scoreboard objectives add zy.leave dummy", f"scoreboard objectives add zy.leave dummy\nscoreboard objectives add {obj} dummy", 1)
if "#1m zy.tmp" not in s: s = s.replace("scoreboard players set #k8 zy.tmp 8", "scoreboard players set #k8 zy.tmp 8\nscoreboard players set #1m zy.tmp 1000000", 1)
open(lp, "w", encoding="utf-8", newline="\n").write(s)
print("ok", len(ov_list), "chrono overlays")
