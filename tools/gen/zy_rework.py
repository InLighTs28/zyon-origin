# ZyoN — 1.0.0-beta.3 rework (re-runnable on the instance packs):
#  * V (3rd key) held = link view only: no radial console, no chat panel. Card under the crosshair shows the bearer in
#    sight, its link mode and the LIVE effect numbers. Wheel = link mode preset, primary key (or Tab) = seal option.
#  * Player consent = chat pact ([ACCEPT]/[REFUSE], [BREAK PACT], /trigger zy.ok), no more crouching.
#  * Life splits wounds (source healed by what it sends) instead of duplicating them; global damage nerf.
#  * Momentum: repel range fixed, slingshot works on aimed shatter. Rarer network events, scaling with tier.
#  * Emitter recipes shown with Origins crafting_recipe badges.
import json, os, re, shutil
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
R = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy"); LANG = os.path.join(R, "lang")
SP = os.path.dirname(os.path.abspath(__file__))

def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def sub(p, a, b):
    s = rd(p)
    if a not in s:
        assert b in s, (p, a[:80]); return
    wr(p, s.replace(a, b))
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
def T(k): return {"translate": k, "fallback": EN[k]}

# ================================================================== objectives
lp = os.path.join(F, "load.mcfunction"); s = open(lp, encoding="utf-8").read()
for o in ("zy.lmd", "zy.lop", "zy.la2", "zy.la1", "zy.la0", "zy.lb2", "zy.lb1", "zy.lb0", "zy.trust", "zy.req", "zy.reqt",
          "zy.pid", "zy.sling", "zy.lheal", "zy.rr2"):
    if f"add {o} " not in s: s = s.replace("scoreboard objectives add zy.leave dummy", f"scoreboard objectives add zy.leave dummy\nscoreboard objectives add {o} dummy", 1)
if "add zy.ok trigger" not in s: s = s.replace("scoreboard objectives add zy.cfg trigger", "scoreboard objectives add zy.cfg trigger\nscoreboard objectives add zy.ok trigger", 1)
open(lp, "w", encoding="utf-8", newline="\n").write(s)

# ================================================================== V: no wheel, no panel
W("rcon/open.mcfunction", ["# 3rd key held: link view (card under the crosshair, see link/aim)",
                           "scoreboard players set @s zy.con 1", "playsound zy:console.open player @s ~ ~ ~ 0.5 1.2"])
W("rcon/next.mcfunction", ["execute if score @s zy.lcard matches 1 run function zy:link/mode_next"])
W("rcon/prev.mcfunction", ["execute if score @s zy.lcard matches 1 run function zy:link/mode_prev"])
W("rcon/cycle.mcfunction", ["execute if score @s zy.con matches 1 run function zy:link/opt"])
W("rcon/defaults.mcfunction", [
    "# options still set by the player (V + primary key on a bearer)",
    "execute unless score @s zy.p1 matches 0..3 run scoreboard players set @s zy.p1 3",
    "execute unless score @s zy.p3 matches 0..1 run scoreboard players set @s zy.p3 0",
    "execute unless score @s zy.p4 matches 0..1 run scoreboard players set @s zy.p4 0",
    "execute unless score @s zy.p6 matches 0..2 run scoreboard players set @s zy.p6 0",
    "execute unless score @s zy.p12 matches 0..2 run scoreboard players set @s zy.p12 2",
    "execute unless score @s zy.p15 matches 0..1 run scoreboard players set @s zy.p15 1",
    "execute unless score @s zy.p16 matches 0..1 run scoreboard players set @s zy.p16 0",
    "# fixed since beta.3 (link modes replace them)",
    "scoreboard players set @s zy.p0 4", "scoreboard players set @s zy.p2 4", "scoreboard players set @s zy.p5 1",
    "scoreboard players set @s zy.p7 1", "scoreboard players set @s zy.p8 4", "scoreboard players set @s zy.p9 4",
    "scoreboard players set @s zy.p10 4", "scoreboard players set @s zy.p11 4", "scoreboard players set @s zy.p13 0",
    "scoreboard players set @s zy.p14 0"])
W("cfg/run.mcfunction", [
    "execute if score @s zy.cfg matches 1 run function zy:cfg/hud_cycle",
    "execute if score @s zy.cfg matches 2 run function zy:cfg/help",
    "execute if score @s zy.cfg matches 3 run function zy:cfg/hud_guide",
    "execute if score @s zy.cfg matches 4 run function zy:cfg/help",
    "scoreboard players set @s zy.cfg 0", "scoreboard players enable @s zy.cfg"])
if os.path.isdir(os.path.join(F, "panel")): shutil.rmtree(os.path.join(F, "panel"))
for f in ("link/up.mcfunction", "link/down.mcfunction", "seal/leave_tick.mcfunction"):
    if os.path.exists(os.path.join(F, f)): os.remove(os.path.join(F, f))
sub("hud/plate.mcfunction", "execute if score @s zy.con matches 1.. run return run function zy:hud/plate_off\n", "")

# radial console overlays out of the HUD
ap = os.path.join(P, "hud", "alerts.json"); al = jl(ap)
al["overlays"] = [o for o in al["overlays"] if "zy:hud/cons" not in json.dumps(o)]
jd(ap, al)

# Tab still works as an alias, primary key while V is held = option
jd(os.path.join(P, "input", "con_opt.json"), {
    "type": "apoli:action_on_key_press", "key": {"key": "key.origins.primary_active"},
    "condition": {"type": "apoli:key_pressed", "key": {"key": "key.origins.ternary_active"}},
    "entity_action": {"type": "apoli:execute_command", "command": "function zy:rcon/cycle"}, "hidden": True})

# ================================================================== link view: read, mode, option
PRIO = [0, 1, 3, 4, 5, 6, 8, 2, 7]                     # card type = first channel seal on the bearer
BOTH5, BOTH4 = [(4, 4), (4, 0), (0, 4), (2, 2), (0, 0)], [(4, 4), (4, 0), (0, 4), (0, 0)]
W("link/aim.mcfunction", [
    "# every tick from core/tick: while V is held, card of the own bearer in sight (lcard 1) or of the network (lcard 2)",
    "tag @e[tag=zy.lsel] remove zy.lsel",
    "scoreboard players set @s zy.lcard 0",
    "execute unless score @s zy.con matches 1 run return 0",
    "scoreboard players set @s zy.lcard 2",
    "scoreboard players set #ray zy.tmp 0",
    "execute anchored eyes positioned ^ ^ ^0.6 run function zy:link/step",
    "execute unless entity @e[tag=zy.lsel,limit=1] run return run function zy:link/net",
    "scoreboard players set @s zy.lcard 1",
    "scoreboard players set #v1 zy.tmp 0", "scoreboard players set #v2 zy.tmp 0",
    "execute as @e[tag=zy.lsel,limit=1] run function zy:link/read",
    "scoreboard players operation @s zy.lct = #lt zy.tmp",
    "scoreboard players operation @s zy.lmd = #lm zy.tmp",
    "scoreboard players set @s zy.lop 0"] +
    [f"execute if score @s zy.lct matches {t} run scoreboard players operation @s zy.lop = @s zy.{p}" for t, p in ((0, "p1"), (1, "p3"), (2, "p12"), (3, "p4"), (4, "p6"), (7, "p15"))] +
    ["function zy:link/digits",
     "execute if score #g4 zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,1.0,1.0],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 6 force @s"])
W("link/net.mcfunction", ["scoreboard players operation #v1 zy.tmp = @s zy.ntot", "scoreboard players set #v2 zy.tmp 0",
                          "scoreboard players operation @s zy.lop = @s zy.p16", "function zy:link/digits"])
dig = []
for v, p in (("#v1", "la"), ("#v2", "lb")):
    dig += [f"execute if score {v} zy.tmp matches 1000.. run scoreboard players set {v} zy.tmp 999",
            f"execute if score {v} zy.tmp matches ..-1 run scoreboard players set {v} zy.tmp 0",
            f"scoreboard players operation @s zy.{p}2 = {v} zy.tmp", f"scoreboard players operation @s zy.{p}2 /= #100 zy.tmp",
            f"scoreboard players operation @s zy.{p}1 = {v} zy.tmp", f"scoreboard players operation @s zy.{p}1 /= #10 zy.tmp",
            f"scoreboard players operation @s zy.{p}1 %= #10 zy.tmp",
            f"scoreboard players operation @s zy.{p}0 = {v} zy.tmp", f"scoreboard players operation @s zy.{p}0 %= #10 zy.tmp"]
W("link/digits.mcfunction", dig)
cur = "@a[tag=zy.cur,limit=1]"
read = ["# as the bearer in sight: type shown, mode id, live values (#v1/#v2)", "scoreboard players set #lt zy.tmp 9"]
read += [f"execute if entity @s[tag=zy.s{k}] run scoreboard players set #lt zy.tmp {k}" for k in reversed(PRIO)]
read += ["scoreboard players set #lm zy.tmp 7",
         "execute if score #lt zy.tmp matches 2 run scoreboard players set #lm zy.tmp 8",
         "execute if score #lt zy.tmp matches 7 run scoreboard players set #lm zy.tmp 8"]
for t in (1, 4):
    for i, (a, b) in enumerate(BOTH5):
        read.append(f"execute if score #lt zy.tmp matches {t} if score @s zy.lin matches {a} if score @s zy.lout matches {b} run scoreboard players set #lm zy.tmp {i}")
for t in (0, 6):
    read += [f"execute if score #lt zy.tmp matches {t} if score @s zy.lin matches 4 run scoreboard players set #lm zy.tmp 5",
             f"execute if score #lt zy.tmp matches {t} if score @s zy.lin matches 2 run scoreboard players set #lm zy.tmp 6",
             f"execute if score #lt zy.tmp matches {t} if score @s zy.lin matches 0 run scoreboard players set #lm zy.tmp 4"]
for t in (3, 5, 8):
    read += [f"execute if score #lt zy.tmp matches {t} if score @s zy.lout matches 1.. run scoreboard players set #lm zy.tmp 5",
             f"execute if score #lt zy.tmp matches {t} if score @s zy.lout matches 0 run scoreboard players set #lm zy.tmp 4"]
read += ["execute if score #lt zy.tmp matches 0 run function zy:link/val/siphon",
         "execute if score #lt zy.tmp matches 1 run function zy:link/val/life",
         f"execute if score #lt zy.tmp matches 2 run scoreboard players operation #v1 zy.tmp = {cur} zy.rr2",
         "execute if score #lt zy.tmp matches 5 run scoreboard players set #v1 zy.tmp 1",
         "execute if score #lt zy.tmp matches 5 if score @s zy.lout matches 1.. run scoreboard players set #v1 zy.tmp 6",
         "execute if score #lt zy.tmp matches 6 run function zy:link/val/essence"]
W("link/read.mcfunction", read)
W("link/val/siphon.mcfunction", [
    "# same formula as type/siphon/second: tenths of Flux per second", "scoreboard players set #v1 zy.tmp 3",
    "execute if entity @s[type=#zy:hostile] run scoreboard players set #v1 zy.tmp 5",
    "execute if entity @s[type=#zy:colossus] run scoreboard players set #v1 zy.tmp 10",
    "execute if entity @s[type=player] run scoreboard players set #v1 zy.tmp 5",
    f"scoreboard players operation #v1 zy.tmp *= {cur} zy.mul", "scoreboard players operation #v1 zy.tmp *= @s zy.eff",
    "scoreboard players operation #v1 zy.tmp /= #100 zy.tmp", "scoreboard players operation #v1 zy.tmp /= #10 zy.tmp",
    f"execute if score {cur} zy.a8 matches 1 run scoreboard players operation #v1 zy.tmp *= #k5 zy.tmp",
    f"execute if score {cur} zy.a8 matches 1 run scoreboard players operation #v1 zy.tmp /= #k4 zy.tmp",
    "scoreboard players operation #v1 zy.tmp *= @s zy.lin", "scoreboard players operation #v1 zy.tmp /= #k4 zy.tmp",
    "execute if score @s zy.drained matches 1.. run scoreboard players set #v1 zy.tmp 0"])
W("link/val/life.mcfunction", [
    "# % of each wound this bearer sends into the network / % of its share it takes",
    "scoreboard players operation #v1 zy.tmp = #rate zy.tmp", "scoreboard players operation #v1 zy.tmp *= @s zy.lin",
    "scoreboard players operation #v1 zy.tmp /= #k4 zy.tmp",
    "scoreboard players operation #v2 zy.tmp = @s zy.eff", "scoreboard players operation #v2 zy.tmp *= @s zy.lout",
    "scoreboard players operation #v2 zy.tmp /= #k4 zy.tmp"])
W("link/val/essence.mcfunction", [
    "# this bearer's share: tenths of armor, % of base speed (same scale as type/essence/second)",
    "execute store result score #v1 zy.tmp run attribute @s minecraft:generic.armor get 100",
    "execute store result score #v2 zy.tmp run attribute @s minecraft:generic.movement_speed get 100"] + [
    l for v in ("#v1", "#v2") for l in (
        f"scoreboard players operation {v} zy.tmp *= @s zy.eff", f"scoreboard players operation {v} zy.tmp /= #100 zy.tmp",
        f"scoreboard players operation {v} zy.tmp *= @s zy.lin", f"scoreboard players operation {v} zy.tmp /= #k4 zy.tmp",
        f"scoreboard players operation {v} zy.tmp *= #rate zy.tmp", f"scoreboard players operation {v} zy.tmp /= #100 zy.tmp")] + [
    "scoreboard players operation #v1 zy.tmp /= #10 zy.tmp", "scoreboard players operation #v2 zy.tmp *= #2 zy.tmp",
    f"execute if score {cur} zy.tier matches ..4 run scoreboard players set #v1 zy.tmp 0",
    f"execute if score {cur} zy.tier matches ..4 run scoreboard players set #v2 zy.tmp 0"])

def cyc(name, presets, kind):
    n = len(presets); ln = ["scoreboard players set #i zy.tmp -1"]
    for i, p in enumerate(presets):
        if kind == "both": ln.append(f"execute if score @s zy.lin matches {p[0]} if score @s zy.lout matches {p[1]} run scoreboard players set #i zy.tmp {i}")
        else: ln.append(f"execute if score @s zy.{kind} matches {p} run scoreboard players set #i zy.tmp {i}")
    ln += ["scoreboard players operation #nx zy.tmp = #i zy.tmp", "scoreboard players operation #nx zy.tmp += #dir zy.tmp",
           "execute if score #i zy.tmp matches -1 run scoreboard players set #nx zy.tmp 0",
           f"execute if score #nx zy.tmp matches ..-1 run scoreboard players add #nx zy.tmp {n}",
           f"execute if score #nx zy.tmp matches {n}.. run scoreboard players remove #nx zy.tmp {n}"]
    for i, p in enumerate(presets):
        if kind == "both": ln += [f"execute if score #nx zy.tmp matches {i} run scoreboard players set @s zy.lin {p[0]}",
                                 f"execute if score #nx zy.tmp matches {i} run scoreboard players set @s zy.lout {p[1]}"]
        else: ln.append(f"execute if score #nx zy.tmp matches {i} run scoreboard players set @s zy.{kind} {p}")
    ln += ["execute at @s run particle minecraft:electric_spark ~ ~0.4 ~ 0.4 0.1 0.4 0.1 6 force"]
    W(f"link/mode/{name}.mcfunction", ln)
cyc("both5", BOTH5, "both"); cyc("both4", BOTH4, "both"); cyc("in", [4, 2, 0], "lin"); cyc("out", [4, 0], "lout")
W("link/mode/none.mcfunction", ["playsound zy:seal.resist player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.4 1.6"])
W("link/mode.mcfunction", [
    "# as the bearer in sight, #dir = +1 / -1",
    "function zy:link/read",
    "execute if score #lt zy.tmp matches 1 run return run function zy:link/mode/both5",
    "execute if score #lt zy.tmp matches 4 run return run function zy:link/mode/both4",
    "execute if score #lt zy.tmp matches 0 run return run function zy:link/mode/in",
    "execute if score #lt zy.tmp matches 6 run return run function zy:link/mode/in",
    "execute if score #lt zy.tmp matches 3 run return run function zy:link/mode/out",
    "execute if score #lt zy.tmp matches 5 run return run function zy:link/mode/out",
    "execute if score #lt zy.tmp matches 8 run return run function zy:link/mode/out",
    "function zy:link/mode/none"])
for nm, d, pitch in (("mode_next", 1, 1.5), ("mode_prev", -1, 1.1)):
    W(f"link/{nm}.mcfunction", [f"scoreboard players set #dir zy.tmp {d}", "execute as @e[tag=zy.lsel,limit=1] run function zy:link/mode",
                                f"playsound zy:ui.tick player @s ~ ~ ~ 0.5 {pitch}"])
OPTS = {0: ("p1", 4), 1: ("p3", 2), 2: ("p12", 3), 3: ("p4", 2), 4: ("p6", 3), 7: ("p15", 2)}
for t, (p, n) in OPTS.items():
    W(f"link/opt/{p}.mcfunction", [f"scoreboard players add @s zy.{p} 1", f"execute if score @s zy.{p} matches {n}.. run scoreboard players set @s zy.{p} 0",
                                   "playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.8"])
W("link/opt/p16.mcfunction", ["scoreboard players add @s zy.p16 1", "execute if score @s zy.p16 matches 2.. run scoreboard players set @s zy.p16 0",
                              "playsound zy:net.anchor player @s ~ ~ ~ 0.5 1.6"])
W("link/opt.mcfunction", ["# V + primary key (or Tab): option of the seal in sight, network overload interlock when nothing is in sight",
                          "execute if score @s zy.lcard matches 2 run return run function zy:link/opt/p16",
                          "execute unless score @s zy.lcard matches 1 run return 0"] +
  [f"execute if score @s zy.lct matches {t} run return run function zy:link/opt/{p}" for t, (p, n) in OPTS.items()] +
  ["playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6"])
sub("network/links.mcfunction", "execute store result storage zy:m r.r2 int 1 run scoreboard players get #r2 zy.tmp",
    "execute store result storage zy:m r.r2 int 1 run scoreboard players get #r2 zy.tmp\nscoreboard players operation @s zy.rr2 = #r2 zy.tmp")

# ------------------------------------------------------------------ card texts
def sc(o, v, cmp="=="): return {"type": "apoli:scoreboard", "objective": o, "comparison": cmp, "compare_to": v}
def AND(*c): return {"type": "apoli:and", "conditions": list(c)}
def OR(*c): return {"type": "apoli:or", "conditions": list(c)}
TERM = "zy:term"; GREY, WHITE = "#9aa4b8", "#e6f7ff"
SEAL = {0: ("siphon", "#a569f0"), 1: ("life", "#f04048"), 2: ("relay", "#ff9628"), 3: ("momentum", "#409cff"), 4: ("alteration", "#60dc60"),
        5: ("erase", "#dce4ff"), 6: ("essence", "#ffc838"), 7: ("anchor", "#e850e8"), 8: ("reveal", "#40e8e8")}
MODES = [("FULL ◂▸", "PLEIN ◂▸", "#5ae6ff"), ("GIVES ▸", "DONNE ▸", "#c08cff"), ("◂ RECEIVES", "◂ REÇOIT", "#ffc040"),
         ("HALF ◂▸", "DEMI ◂▸", "#8fb4d8"), ("CUT", "COUPÉ", "#ff5a5a"), ("ACTIVE", "ACTIF", "#60dc60"),
         ("HALF FLOW", "DEMI-DÉBIT", "#8fb4d8"), ("CUSTOM", "LIBRE", WHITE), ("NO CHANNEL", "SANS CANAL", "#5a6478")]
for i, (e, f, c) in enumerate(MODES): L(f"zy.card.mode.{i}", "  " + e, "  " + f)
def txt(k, col=GREY): return {"translate": k, "fallback": EN[k], "font": TERM, "color": col}
def digits(base, p, fmt, col=WHITE):
    out = []
    for x in range(1, 10): out.append({"text": {"text": str(x), "font": TERM, "color": col}, "condition": AND(*base, sc(f"zy.{p}2", x))})
    for x in range(10):
        extra = [] if (fmt == "t" or x > 0) else [OR(sc(f"zy.{p}2", 1, ">="))]
        out.append({"text": {"text": str(x), "font": TERM, "color": col}, "condition": AND(*base, sc(f"zy.{p}1", x), *extra)})
    if fmt == "t": out.append({"text": {"text": ".", "font": TERM, "color": col}, "condition": AND(*base)})
    for x in range(10): out.append({"text": {"text": str(x), "font": TERM, "color": col}, "condition": AND(*base, sc(f"zy.{p}0", x))})
    return out
L("zy.card.plus", "  +", "  +"); L("zy.card.flux_s", " FLUX/S", " FLUX/S"); L("zy.card.stop", "  STOP AT ", "  ARRÊT À ")
for i, v in enumerate(("10", "14", "18", "20")): L(f"zy.card.stop.{i}", v, v)
L("zy.card.send", "  SENDS ", "  ENVOIE "); L("zy.card.recv", "%  TAKES ", "%  REÇOIT "); L("zy.card.pct", "%", "%")
L("zy.card.you.0", "  YOU: LINKED", "  TOI : LIÉ"); L("zy.card.you.1", "  YOU: ISOLATED", "  TOI : ISOLÉ")
L("zy.card.range", "  RANGE ", "  PORTÉE "); L("zy.card.m", " M", " M")
for i, v in enumerate(("  (50 %)", "  (75 %)", "  (100 %)")): L(f"zy.card.rr.{i}", v, v)
L("zy.card.mom.0", "  PULLS BEYOND 4 M", "  ATTIRE AU-DELÀ DE 4 M"); L("zy.card.mom.1", "  PUSHES UNDER 7 M", "  REPOUSSE SOUS 7 M")
L("zy.card.alt.0", "  SHARES: HARMFUL", "  PARTAGE : NÉFASTES"); L("zy.card.alt.1", "  SHARES: BENEFICIAL", "  PARTAGE : BÉNÉFIQUES")
L("zy.card.alt.2", "  SHARES: ALL", "  PARTAGE : TOUS")
L("zy.card.cost", "  UPKEEP ", "  COÛT "); L("zy.card.arm", " ARMOR  +", " ARMURE  +"); L("zy.card.spd", "% SPEED", "% VITESSE")
L("zy.card.anc.0", "  ON SHATTER: RECALL", "  À LA RUPTURE : RAPPEL"); L("zy.card.anc.1", "  ON SHATTER: SWAP", "  À LA RUPTURE : ÉCHANGE")
L("zy.card.rev", "  GLOWS · NO INVISIBILITY", "  BRILLE · PLUS D'INVISIBILITÉ")
L("zy.card.net", "◆ NETWORK  ", "◆ RÉSEAU  "); L("zy.card.nodes", " NODES  OVERLOAD: ", " NŒUDS  SURCHARGE : ")
L("zy.card.ov.0", "ARMED", "ARMÉE"); L("zy.card.ov.1", "LOCKED", "VERROUILLÉE")
L("zy.card.hint.mo", "WHEEL: LINK MODE · PRIMARY KEY: OPTION", "MOLETTE : MODE DU LIEN · TOUCHE PRINCIPALE : OPTION")
L("zy.card.hint.m", "WHEEL: LINK MODE", "MOLETTE : MODE DU LIEN")
L("zy.card.hint.o", "PRIMARY KEY: OPTION", "TOUCHE PRINCIPALE : OPTION")
L("zy.card.hint.net", "AIM AT ONE OF YOUR BEARERS · PRIMARY KEY: OVERLOAD", "VISE UN DE TES PORTEURS · TOUCHE PRINCIPALE : SURCHARGE")
B1 = sc("zy.lcard", 1)
def opt(t, keys, col=WHITE):
    return [{"text": txt(k, col), "condition": AND(B1, sc("zy.lct", t), sc("zy.lop", i))} for i, k in enumerate(keys)]
def st(t, k, col=GREY, *extra): return {"text": txt(k, col), "condition": AND(B1, sc("zy.lct", t), *extra)}
card = []
for k, (name, col) in SEAL.items():
    card.append({"text": {"text": "", "extra": [{"text": "◆ ", "font": TERM, "color": col}, {"translate": f"zy.hud.dial.{name}", "fallback": name.upper(), "font": TERM, "color": col}]},
                 "condition": AND(B1, sc("zy.lct", k))})
for i, (_, _, c) in enumerate(MODES): card.append({"text": txt(f"zy.card.mode.{i}", c), "condition": AND(B1, sc("zy.lmd", i))})
bt = lambda t: [B1, sc("zy.lct", t)]
card += [st(0, "zy.card.plus", WHITE)] + digits(bt(0), "la", "t") + [st(0, "zy.card.flux_s"), st(0, "zy.card.stop")] + opt(0, [f"zy.card.stop.{i}" for i in range(4)])
card += [st(1, "zy.card.send")] + digits(bt(1), "la", "i") + [st(1, "zy.card.recv")] + digits(bt(1), "lb", "i") + [st(1, "zy.card.pct")] + opt(1, ["zy.card.you.0", "zy.card.you.1"], GREY)
card += [st(2, "zy.card.range")] + digits(bt(2), "la", "i") + [st(2, "zy.card.m")] + opt(2, [f"zy.card.rr.{i}" for i in range(3)], GREY)
card += opt(3, ["zy.card.mom.0", "zy.card.mom.1"]) + opt(4, ["zy.card.alt.0", "zy.card.alt.1", "zy.card.alt.2"])
card += [st(5, "zy.card.cost")] + digits(bt(5), "la", "t") + [st(5, "zy.card.flux_s")]
card += [st(6, "zy.card.plus", WHITE)] + digits(bt(6), "la", "t") + [st(6, "zy.card.arm")] + digits(bt(6), "lb", "i") + [st(6, "zy.card.spd")]
card += opt(7, ["zy.card.anc.0", "zy.card.anc.1"]) + [st(8, "zy.card.rev", GREY, sc("zy.lmd", 5))]
B2 = [sc("zy.lcard", 2)]
card += [{"text": txt("zy.card.net", "#5ae6ff"), "condition": AND(*B2)}] + digits(B2, "la", "i") + [{"text": txt("zy.card.nodes"), "condition": AND(*B2)}]
card += [{"text": txt("zy.card.ov.0", "#ff5a5a"), "condition": AND(*B2, sc("zy.lop", 0))}, {"text": txt("zy.card.ov.1", "#60dc60"), "condition": AND(*B2, sc("zy.lop", 1))}]
TAG = "_zyc"
for e in card: e[TAG] = 1
hints = [{"text": txt("zy.card.hint.mo", "#7a8498"), "condition": AND(B1, OR(*[sc("zy.lct", t) for t in (0, 1, 3, 4)]))},
         {"text": txt("zy.card.hint.m", "#7a8498"), "condition": AND(B1, OR(*[sc("zy.lct", t) for t in (5, 6, 8)]))},
         {"text": txt("zy.card.hint.o", "#7a8498"), "condition": AND(B1, OR(*[sc("zy.lct", t) for t in (2, 7)]))},
         {"text": txt("zy.card.hint.net", "#7a8498"), "condition": AND(*B2)}]
tp = os.path.join(P, "hud", "text.json"); tj = jl(tp)
acts = tj["entity_action"]["actions"]
def bar(n):
    b = [a for a in acts if a.get("bar") == n]
    if b: return b[0]
    acts.append({"type": "apoli:text", "bar": n, "text": []}); return acts[-1]
def is_link(e):
    s = json.dumps(e); return '"zy.lcard"' in s or "zy.link." in s or "zy.card." in s
sb = bar("subtitle"); sb["text"] = [e for e in sb["text"] if not is_link(e)] + card
for e in sb["text"]: e.pop(TAG, None)
ab = bar("actionbar"); ab["text"] = [e for e in ab["text"] if not is_link(e)] + hints
# top-centre: drop the console texts, notifications no longer hidden while V is held
def strip_con(c):
    if isinstance(c, dict) and c.get("type") == "apoli:and":
        c["conditions"] = [x for x in (strip_con(y) for y in c["conditions"]) if x is not None]
        return c if c["conditions"] else None
    if isinstance(c, dict) and c.get("objective") == "zy.con" and c.get("compare_to") == 0: return None
    return c
top = bar("top_center"); keep = []
for e in top["text"]:
    s = json.dumps(e)
    if "zy.pcur" in s or re.search(r'"objective": "zy\.con", "comparison": "(==|>=)", "compare_to": 1', s): continue
    if "condition" in e:
        c = strip_con(e["condition"])
        if c is None: e.pop("condition")
        else: e["condition"] = c
    keep.append(e)
top["text"] = keep
jd(tp, tj)

# ================================================================== consent: chat pact
sub("seal/place_check.mcfunction",
    "unless entity @e[tag=zy.tgt,type=player,predicate=zy:sneaking,limit=1] run return run function zy:msg/no_consent",
    "unless score @e[tag=zy.tgt,type=player,limit=1] zy.trust = @s zy.pid run return run function zy:pact/ask")
s = rd("core/begin.mcfunction")
if "zy.pid" not in s: wr("core/begin.mcfunction", s.replace("function zy:core/stats\n", "function zy:core/stats\nexecute unless score @s zy.pid matches 1.. run function zy:pact/pid\n", 1))
W("pact/pid.mcfunction", ["# permanent pact id (zy.id changes on every death, the pact must not)",
                          "scoreboard players add #pid zy.pid 1", "scoreboard players operation @s zy.pid = #pid zy.pid"])
W("msg/no_consent.mcfunction", [f"scoreboard players set {cur} zy.note 93", f"scoreboard players set {cur} zy.msg 50",
                                f"execute as {cur} at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.6 1.2"])
W("pact/ask.mcfunction", ["# as the ZyoN: the target player has not accepted a pact with you",
                          "function zy:msg/no_consent", "execute store result score #gt zy.tmp run time query gametime",
                          "scoreboard players operation #pp zy.tmp = @s zy.pid",
                          "execute as @e[tag=zy.tgt,type=player,limit=1] at @s run function zy:pact/ask_target"])
W("pact/ask_target.mcfunction", ["# same request again within 5 s: not repeated",
                                 "scoreboard players operation #gd zy.tmp = #gt zy.tmp", "scoreboard players operation #gd zy.tmp -= @s zy.reqt",
                                 "execute if score @s zy.req = #pp zy.tmp if score #gd zy.tmp matches 0..99 run return 0",
                                 "scoreboard players operation @s zy.req = #pp zy.tmp", "scoreboard players operation @s zy.reqt = #gt zy.tmp",
                                 "scoreboard players set @s zy.ok 0", "scoreboard players enable @s zy.ok",
                                 "execute store result storage zy:m pact.id int 1 run scoreboard players get #pp zy.tmp",
                                 "function zy:pact/ask_msg with storage zy:m pact", "playsound zy:ui.open player @s ~ ~ ~ 0.6 1.4"])
L("zy.pact.ask", " wants to link you to their network (shared wounds and effects, pull, stats…). ",
  " veut te lier à son réseau (blessures et effets partagés, attraction, stats…). ")
L("zy.pact.accept", "[ACCEPT]", "[ACCEPTER]"); L("zy.pact.refuse", "[REFUSE]", "[REFUSER]")
L("zy.pact.accept_hover", "This ZyoN may seal you until you break the pact", "Ce ZyoN pourra te sceller jusqu'à ce que tu rompes le pacte")
L("zy.pact.accepted", "Pact accepted: this ZyoN can now link you. ", "Pacte accepté : ce ZyoN peut maintenant te lier. ")
L("zy.pact.break", "[BREAK PACT]", "[ROMPRE LE PACTE]")
L("zy.pact.break_hover", "Leaves the network now; they will have to ask again", "Quitte le réseau tout de suite ; il devra redemander")
L("zy.pact.told_ok", " accepted your pact: touch them again to seal.", " a accepté ton pacte : touche-le à nouveau pour le sceller.")
L("zy.pact.told_no", " refused your pact.", " a refusé ton pacte.")
L("zy.pact.refused", "Pact refused.", "Pacte refusé.")
L("zy.pact.sealed", " linked you to their network. ", " t'a lié à son réseau. ")
L("zy.pact.revoked", "Pact broken: no ZyoN can seal you without asking again.", "Pacte rompu : aucun ZyoN ne peut te sceller sans redemander.")
L("zy.pact.pvp", "PvP mode: the seal holds until it fades.", "Mode PvP : le sceau tient jusqu'à ce qu'il s'éteigne.")
def tj_(o): return json.dumps(o, ensure_ascii=False)
brk = {**T("zy.pact.break"), "color": "#ffc040", "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set -1"},
       "hoverEvent": {"action": "show_text", "contents": T("zy.pact.break_hover")}}
W("pact/ask_msg.mcfunction", ["$tellraw @s " + tj_(["", {"text": "\n◆ ", "color": "#5ae6ff"}, {"selector": cur, "color": "white"}, {**T("zy.pact.ask"), "color": "gray"}, "\n",
    {**T("zy.pact.accept"), "color": "green", "bold": True, "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set $(id)"},
     "hoverEvent": {"action": "show_text", "contents": T("zy.pact.accept_hover")}}, "   ",
    {**T("zy.pact.refuse"), "color": "red", "bold": True, "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set -2"}}])])
W("pact/rearm.mcfunction", ["scoreboard players set @s zy.ok 0", "scoreboard players enable @s zy.ok"])
W("pact/accept.mcfunction", ["execute unless score @s zy.ok = @s zy.req run return run function zy:pact/rearm",
                             "scoreboard players operation @s zy.trust = @s zy.ok", "scoreboard players operation #pp zy.tmp = @s zy.ok",
                             "scoreboard players reset @s zy.req", "tag @s add zy.pactme",
                             "tellraw @s " + tj_(["", {"text": "◆ ", "color": "#60dc60"}, {**T("zy.pact.accepted"), "color": "gray"}, brk]),
                             "execute as @a[tag=zy.z] if score @s zy.pid = #pp zy.tmp at @s run function zy:pact/told_ok",
                             "tag @s remove zy.pactme", "function zy:pact/rearm"])
W("pact/told_ok.mcfunction", ["tellraw @s " + tj_(["", {"text": "◆ ", "color": "#60dc60"}, {"selector": "@a[tag=zy.pactme,limit=1]", "color": "white"}, {**T("zy.pact.told_ok"), "color": "gray"}]),
                              "playsound zy:net.confirm player @s ~ ~ ~ 0.6 1.6"])
W("pact/neg.mcfunction", ["execute if score @s zy.ok matches -2 run function zy:pact/refuse",
                          "execute if score @s zy.ok matches -1 run function zy:pact/revoke", "function zy:pact/rearm"])
W("pact/refuse.mcfunction", ["scoreboard players operation #pp zy.tmp = @s zy.req", "scoreboard players reset @s zy.req", "tag @s add zy.pactme",
                             "execute as @a[tag=zy.z] if score @s zy.pid = #pp zy.tmp run tellraw @s " + tj_(["", {"text": "◆ ", "color": "#ff5a5a"}, {"selector": "@a[tag=zy.pactme,limit=1]", "color": "white"}, {**T("zy.pact.told_no"), "color": "gray"}]),
                             "tag @s remove zy.pactme",
                             "tellraw @s " + tj_(["", {"text": "◆ ", "color": "#ff5a5a"}, {**T("zy.pact.refused"), "color": "gray"}])])
W("pact/revoke.mcfunction", ["scoreboard players reset @s zy.trust", "scoreboard players reset @s zy.req",
                             "execute if score #pvp zy.cfg matches 1 if entity @s[tag=zy.m] unless score @s zy.owner = @s zy.id run tellraw @s " + tj_(["", {"text": "◆ ", "color": "#ffc040"}, {**T("zy.pact.pvp"), "color": "gray"}]),
                             "execute unless score #pvp zy.cfg matches 1 if entity @s[tag=zy.m] unless score @s zy.owner = @s zy.id at @s run function zy:seal/self_release",
                             "tellraw @s " + tj_(["", {"text": "◆ ", "color": "#a569f0"}, {**T("zy.pact.revoked"), "color": "gray"}])])
W("pact/sealed_msg.mcfunction", ["scoreboard players enable @s zy.ok",
                                 "execute unless score #pvp zy.cfg matches 1 run tellraw @s " + tj_(["", {"text": "◆ ", "color": "#5ae6ff"}, {"selector": cur, "color": "white"}, {**T("zy.pact.sealed"), "color": "gray"}, brk]),
                                 "execute if score #pvp zy.cfg matches 1 run tellraw @s " + tj_(["", {"text": "◆ ", "color": "#5ae6ff"}, {"selector": cur, "color": "white"}, {**T("zy.pact.sealed"), "color": "gray"}])])
s = rd("seal/apply.mcfunction")
if "pact/sealed_msg" not in s:
    wr("seal/apply.mcfunction", "execute unless entity @s[tag=zy.m] if entity @s[type=player,tag=!zy.cur] run function zy:pact/sealed_msg\n" + s)
sub("seal/self_release.mcfunction", "title @s actionbar {\"translate\":\"zy.hud.note.msg.left\",\"fallback\":\"SEAL BROKEN · YOU LEFT THE NETWORK\",\"color\":\"#a569f0\"}\n", "")
sub("tick.mcfunction", "execute as @a[tag=zy.m] at @s run function zy:seal/leave_tick\n",
    "execute as @a[scores={zy.ok=1..}] run function zy:pact/accept\nexecute as @a[scores={zy.ok=..-1}] run function zy:pact/neg\n")
s = rd("global_second.mcfunction")
if "zy.ok" not in s: wr("global_second.mcfunction", s.rstrip("\n") + "\nscoreboard players enable @a zy.ok\n")

# ================================================================== Life: wounds are split, the source is healed by what it sends
W("type/life/spread.mcfunction", [
    "# as a Life bearer that just lost HP: it sends (rate x IN) of the wound, split between the bearers that receive (OUT > 0),",
    "# and gets back what was really delivered. Redistribution only: the network adds no damage.",
    "tag @s add zy.src",
    "scoreboard players operation #d zy.tmp = @s zy.dmg", "scoreboard players operation #d zy.tmp *= #rate zy.tmp",
    "scoreboard players operation #d zy.tmp /= #100 zy.tmp", "scoreboard players operation #d zy.tmp *= @s zy.lin",
    "scoreboard players operation #d zy.tmp /= #k4 zy.tmp",
    "execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s1,tag=!zy.src,tag=!zy.iso,scores={zy.lout=1..}]",
    "execute if score #n zy.tmp matches 2.. run scoreboard players operation #d zy.tmp /= #n zy.tmp",
    "scoreboard players set #tot zy.tmp 0",
    "execute if score #d zy.tmp matches 1.. if score #n zy.tmp matches 1.. as @e[tag=zy.mine,tag=zy.s1,tag=!zy.src,tag=!zy.iso,scores={zy.lout=1..}] at @s run function zy:type/life/receive",
    "execute if score #tot zy.tmp matches 1.. run function zy:type/life/heal_mark",
    "tag @s remove zy.src"])
s = rd("type/life/receive.mcfunction")
if "#tot" not in s:
    s = s.replace("scoreboard players operation @s zy.acc += #a zy.tmp\n", "scoreboard players operation @s zy.acc += #a zy.tmp\nscoreboard players operation #tot zy.tmp += #a zy.tmp\n")
    wr("type/life/receive.mcfunction", s)
BITS = [128, 64, 32, 16, 8, 4, 2, 1]
W("type/life/heal_mark.mcfunction", ["# tenths of HP to give back, as tags read by the power zy:lifeheal (Apoli heal works on players too)",
    "scoreboard players operation #h zy.tmp = #tot zy.tmp", "execute if score #h zy.tmp matches 256.. run scoreboard players set #h zy.tmp 255"] +
    [l for b in BITS for l in (f"execute if score #h zy.tmp matches {b}.. run tag @s add zy.hb{b}", f"execute if score #h zy.tmp matches {b}.. run scoreboard players remove #h zy.tmp {b}")] +
    [f"scoreboard players set {cur} zy.lheal 1"])
W("type/life/heal_done.mcfunction", [f"tag @e[tag=zy.hb{b}] remove zy.hb{b}" for b in BITS] + ["scoreboard players set @s zy.lheal 0"])
jd(os.path.join(P, "lifeheal.json"), {"type": "apoli:action_over_time", "hidden": True, "interval": 1,
    "condition": {"type": "apoli:scoreboard", "objective": "zy.lheal", "comparison": ">=", "compare_to": 1},
    "entity_action": {"type": "apoli:and", "actions": [
        {"type": "apoli:selector_action", "selector": f"@e[tag=zy.hb{b}]", "bientity_action": {"type": "apoli:target_action", "action": {"type": "apoli:heal", "amount": b / 10}}} for b in BITS] +
        [{"type": "apoli:execute_command", "command": "function zy:type/life/heal_done"}]}})
s = rd("type/life/release.mcfunction")
s = s.replace("scoreboard players set #k zy.tmp 5\n", "scoreboard players set #k zy.tmp 3\n").replace("run scoreboard players set #k zy.tmp 10\n", "run scoreboard players set #k zy.tmp 6\n")
wr("type/life/release.mcfunction", s)

# ================================================================== Momentum: repel acts when close, slingshot on any shatter
s = rd("core/half.mcfunction")
s = re.sub(r"execute if score @s zy\.p5 matches 0 .*\n", "", s)
s = re.sub(r"execute if score @s zy\.p5 matches 2 .*\n", "", s)
s = re.sub(r"execute if score @s zy\.p5 matches 1 .*\n",
           "execute if score @s zy.p4 matches 0 as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.lout=1..}] at @s unless entity @a[tag=zy.cur,distance=..4] run function zy:type/momentum/pull\n"
           "execute if score @s zy.p4 matches 1 as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.lout=1..}] at @s if entity @a[tag=zy.cur,distance=..7] run function zy:type/momentum/pull\n", s)
wr("core/half.mcfunction", s)
sub("seal/release.mcfunction", "execute if entity @s[tag=zy.s3] run particle dust{color:[0.25,0.61,1.00],scale:1.6} ~ ~1 ~ 0.5 0.5 0.5 0 40 force\n",
    "execute if entity @s[tag=zy.s3] run particle dust{color:[0.25,0.61,1.00],scale:1.6} ~ ~1 ~ 0.5 0.5 0.5 0 40 force\n"
    "execute if entity @s[tag=zy.s3] if score @a[tag=zy.cur,limit=1] zy.tier matches 4.. run function zy:type/momentum/sling\n")
W("type/momentum/sling.mcfunction", ["# read next by the power zy:sling (Apoli velocity works on players too)", "tag @s add zy.slingme", f"scoreboard players set {cur} zy.sling 1"])
W("type/momentum/sling_done.mcfunction", ["tag @e[tag=zy.slingme] remove zy.slingme", "scoreboard players set @s zy.sling 0"])
jd(os.path.join(P, "sling.json"), {"type": "apoli:action_over_time", "hidden": True, "interval": 1,
    "condition": {"type": "apoli:scoreboard", "objective": "zy.sling", "comparison": ">=", "compare_to": 1},
    "entity_action": {"type": "apoli:and", "actions": [
        {"type": "apoli:selector_action", "selector": "@e[tag=zy.slingme]", "bientity_action": {"type": "apoli:add_velocity", "reference": "rotation", "x": 0, "y": 0.6, "z": 2.2}},
        {"type": "apoli:execute_command", "command": "function zy:type/momentum/sling_done"}]}})
tp2 = os.path.join(P, "touch.json"); to = jl(tp2)
acts2 = to["bientity_action"]["actions"]
to["bientity_action"]["actions"] = [a for a in acts2 if not (a.get("type") == "apoli:if_else" and "add_velocity" in json.dumps(a))]
jd(tp2, to)

# ================================================================== other seal fixes
sub("type/alteration/second.mcfunction", "execute if score @a[tag=zy.cur,limit=1] zy.p7 matches 1 if score", "execute unless score @a[tag=zy.cur,limit=1] zy.p6 matches 1 if score")
sub("type/essence/second.mcfunction", "execute if score #atk zy.tmp matches 801.. run scoreboard players set #atk zy.tmp 800", "execute if score #atk zy.tmp matches 201.. run scoreboard players set #atk zy.tmp 200")

# ================================================================== rarer network events, more with each tier
RNG = {0: (150, 240), 1: (120, 200), 2: (100, 170), 3: (85, 140), 4: (70, 120), 5: (60, 100), 6: (50, 85), 7: (40, 70)}
s = rd("ev/start.mcfunction")
s = re.sub(r"execute store result score @s zy\.evcd run random value [^\n]*\n(execute if score @s zy\.tier matches \d+\.?\.? store result score @s zy\.evcd run random value [^\n]*\n)*",
           "".join([f"execute store result score @s zy.evcd run random value {RNG[0][0]}..{RNG[0][1]}\n"] +
                   [f"execute if score @s zy.tier matches {t}{'..' if t == 7 else ''} store result score @s zy.evcd run random value {a}..{b}\n" for t, (a, b) in RNG.items() if t]), s, count=1)
wr("ev/start.mcfunction", s)
for f in ("core/death.mcfunction", "origin/fresh.mcfunction", "debug/reset.mcfunction"):
    if os.path.exists(os.path.join(F, f)): sub(f, "scoreboard players set @s zy.evcd 25", "scoreboard players set @s zy.evcd 120")

# ================================================================== damage: support frame
jd(os.path.join(D, "tags", "damage_type", "redistributed.json"), {"values": ["zy:link"]})
jd(os.path.join(P, "close_range.json"), {
    "type": "apoli:multiple",
    "name": {"translate": "zy.power.close.name", "fallback": "§cSupport Frame"},
    "description": {"translate": "zy.power.close.desc", "fallback": ""},
    "all": {"type": "apoli:modify_damage_dealt", "damage_condition": {"type": "apoli:in_tag", "tag": "zy:redistributed", "inverted": True},
            "modifier": {"operation": "multiply_total_multiplicative", "amount": -0.4}},
    "far": {"type": "apoli:modify_damage_dealt", "damage_condition": {"type": "apoli:and", "conditions": [
        {"type": "apoli:in_tag", "tag": "zy:ranged_or_spell"}, {"type": "apoli:in_tag", "tag": "zy:seal", "inverted": True}]},
            "modifier": {"operation": "multiply_total_multiplicative", "amount": -0.25}}})
L("zy.power.close.name", "§cSupport Frame", "§cOssature de soutien")
L("zy.power.close.desc", "§7An operator, not a fighter: §fall the damage you deal §7(melee, weapons, seals, overloads) is §c40 % lower§7. Arrows, tridents, thrown weapons and spells §7(vanilla or modded) lose §c25 % more§7 (§c-55 %§7 in total). Life only §fredistributes§7 wounds, so it is not affected.",
  "§7Un opérateur, pas un combattant : §ftous tes dégâts §7(mêlée, armes, sceaux, surcharges) sont §créduits de 40 %§7. Flèches, tridents, armes lancées et sorts §7(vanilla ou moddés) perdent §c25 % de plus§7 (§c-55 %§7 au total). La Vie ne fait que §fredistribuer§7 les blessures : elle n'est pas touchée.")
jd(os.path.join(P, "close_range.json"), {**jl(os.path.join(P, "close_range.json")), "description": T("zy.power.close.desc")})

# ================================================================== Emitter recipes as Origins crafting badges
def rres(n): return jl(os.path.join(D, "recipe", f"emitter_{n}.json"))["result"]
SHARD = {"type": "neoforge:components", "items": "minecraft:debug_stick", "components": {"minecraft:custom_model_data": 7300}}
def EMIT(n): return {"type": "neoforge:components", "items": "minecraft:warped_fungus_on_a_stick", "components": {"minecraft:custom_model_data": 7310 + n}}
r1 = jl(os.path.join(D, "recipe", "emitter_1.json")); r1 = {**r1, "key": {**r1["key"], "S": SHARD}}
recipes = {1: r1}
for n, (tmpl, add) in {2: (SHARD, {"item": "minecraft:gold_block"}), 3: (SHARD, {"item": "minecraft:diamond"}),
                       4: ({"item": "minecraft:netherite_upgrade_smithing_template"}, {"item": "minecraft:netherite_ingot"})}.items():
    recipes[n] = {"type": "minecraft:crafting_shapeless", "category": "equipment", "ingredients": [tmpl, EMIT(n - 1), add], "result": rres(n)}
L("zy.forge.1", "§bMk I §7· crafting table", "§bMk I §7· établi")
L("zy.forge.2", "§aMk II §7· smithing table (Sigilite + Mk I + gold block)", "§aMk II §7· table de forgeron (Sigilite + Mk I + bloc d'or)")
L("zy.forge.3", "§9Mk III §7· smithing table (Sigilite + Mk II + diamond)", "§9Mk III §7· table de forgeron (Sigilite + Mk II + diamant)")
L("zy.forge.4", "§dMk IV §7· smithing table (netherite template + Mk III + ingot)", "§dMk IV §7· table de forgeron (modèle de netherite + Mk III + lingot)")
L("zy.power.forge.name", "§dEmitter Forge", "§dForge de l'Émetteur")
L("zy.power.forge.desc", "§7Hover the badges: each one shows a recipe of the Link Emitter. The Sigilite shard comes from deepslate ores (§fSigilite Sense§7).",
  "§7Survole les badges : chacun montre une recette de l'Émetteur de liaison. L'éclat de Sigilite vient des minerais de deepslate (§fSens de la Sigilite§7).")
jd(os.path.join(P, "lore", "forge.json"), {"type": "apoli:simple", "name": T("zy.power.forge.name"), "description": T("zy.power.forge.desc"),
    "badges": [{"type": "origins:crafting_recipe", "sprite": "zy:textures/gui/badge/cost.png", "fallback": "origins:textures/gui/badge/isaacfanta/recipe.png",
                "recipe": recipes[n], "prefix": T(f"zy.forge.{n}")} for n in (1, 2, 3, 4)]})
ep = os.path.join(P, "emitter.json"); em = jl(ep)
em["badges"] = [b for b in em["badges"] if "zy.badge.emitter.craft" not in json.dumps(b)]
jd(ep, em)

# ================================================================== origin power list
op = os.path.join(D, "origins", "zyon.json"); og = jl(op)
for pw, after in (("zy:lore/forge", "zy:emitter"), ("zy:input/con_opt", "zy:input/con_tab"), ("zy:lifeheal", "zy:engine"), ("zy:sling", "zy:lifeheal")):
    if pw not in og["powers"]: og["powers"].insert(og["powers"].index(after) + 1, pw)
jd(op, og)

# ================================================================== texts
L("zy.power.console.name", "§bLink View", "§bVue de liaison")
L("zy.power.console.desc", "§7Look at a bearer: §blink mode and live effect§7, right under the crosshair.",
  "§7Regarde un porteur : §bmode du lien et effet en direct§7, juste sous le réticule.")
L("zy.badge.console.key",
  "§b§lCONTROLS\n§f3rd key (V), tap §8→ §7Siphon ⇄ last seal\n§f3rd key (V), hold §8→ §7link view: look at one of your bearers, its card appears under the crosshair\n§fWheel §8→ §7link mode (full, gives, receives, half, cut…)\n§fPrimary key (or Tab) §8→ §7option of that seal\n§fNothing in sight §8→ §7network card, primary key = overload interlock\n§8The card's numbers change as you scroll: you see what each setting does.",
  "§b§lCOMMANDES\n§f3e touche (V), appui §8→ §7Siphon ⇄ dernier sceau\n§f3e touche (V), maintien §8→ §7vue de liaison : regarde un de tes porteurs, sa carte s'affiche sous le réticule\n§fMolette §8→ §7mode du lien (plein, donne, reçoit, demi, coupé…)\n§fTouche principale (ou Tab) §8→ §7option de ce sceau\n§fRien en vue §8→ §7carte du réseau, touche principale = verrou de surcharge\n§8Les chiffres de la carte changent quand tu tournes la molette : tu vois ce que fait chaque réglage.")
L("zy.badge.console.params",
  "§d§lOPTIONS §8(V + primary key)\n§f§5Siphon §8→ §7stop at Flux 10 / 14 / 18 / 20\n§f§cLife §8→ §7you linked / isolated\n§f§6Relay §8→ §7range 50 / 75 / 100 %\n§f§9Momentum §8→ §7pull (beyond 4 m) / push (under 7 m)\n§f§aAlteration §8→ §7harmful (+ fire) / beneficial / all\n§f§dAnchor §8→ §7recall / swap\n§fNetwork §8→ §7overload armed / locked",
  "§d§lOPTIONS §8(V + touche principale)\n§f§5Siphon §8→ §7arrêt à Flux 10 / 14 / 18 / 20\n§f§cVie §8→ §7toi lié / isolé\n§f§6Relais §8→ §7portée 50 / 75 / 100 %\n§f§9Élan §8→ §7attirer (au-delà de 4 m) / repousser (sous 7 m)\n§f§aAltération §8→ §7néfastes (+ feu) / bénéfiques / tous\n§f§dAncre §8→ §7rappel / échange\n§fRéseau §8→ §7surcharge armée / verrouillée")
L("zy.badge.network.duplex",
  "§b§lLINKS · MODES\n§fEach bearer has its own link mode (V + wheel):\n§b FULL §8→ §7sends into your network and receives from it\n§d GIVES §8→ §7only sends (drain, wounds, effects, stats)\n§6 RECEIVES §8→ §7only receives (wounds, effects, pull, erase, reveal)\n§7 HALF / HALF FLOW §8→ §7at 50 %\n§c CUT §8→ §7link paused (pulses stop)\n§8Siphon and Essence only send; Momentum, Erase and Reveal only act on the bearer: ACTIVE / CUT.",
  "§b§lLIENS · MODES\n§fChaque porteur a son propre mode de lien (V + molette) :\n§b PLEIN §8→ §7envoie dans ton réseau et en reçoit\n§d DONNE §8→ §7envoie seulement (drain, blessures, effets, stats)\n§6 REÇOIT §8→ §7reçoit seulement (blessures, effets, attraction, effacement, révélation)\n§7 DEMI / DEMI-DÉBIT §8→ §7à 50 %\n§c COUPÉ §8→ §7lien en pause (plus d'impulsions)\n§8Siphon et Essence ne font qu'envoyer ; Élan, Effacer et Révéler n'agissent que sur le porteur : ACTIF / COUPÉ.")
L("zy.badge.network.mp",
  "§a§lMULTIPLAYER\n§fSealing another player §8→ §7they get a pact request in chat §a[ACCEPT] §c[REFUSE]§7; once accepted you can seal them freely\n§fSealed player §8→ §7§e[BREAK PACT]§7 in chat or /trigger zy.ok set -1, anytime\n§fServer PvP §8→ §7an op runs /function zy:admin/pvp_on (no pact, seals hold until they fade)\n§fSiphon §8→ §7each being can be drained once, then rests 3 min",
  "§a§lMULTIJOUEUR\n§fSceller un autre joueur §8→ §7il reçoit une demande de pacte dans le chat §a[ACCEPTER] §c[REFUSER]§7 ; une fois accepté, tu peux le sceller librement\n§fJoueur scellé §8→ §7§e[ROMPRE LE PACTE]§7 dans le chat ou /trigger zy.ok set -1, à tout moment\n§fServeur PvP §8→ §7un op lance /function zy:admin/pvp_on (pas de pacte, les sceaux tiennent jusqu'à s'éteindre)\n§fSiphon §8→ §7chaque être ne se draine qu'une fois, puis repos de 3 min")
L("zy.admin.pvp_off", "ZyoN: PvP mode OFF, players must accept a pact (in chat) before being sealed.",
  "ZyoN : mode PvP DÉSACTIVÉ, les joueurs doivent accepter un pacte (dans le chat) avant d'être scellés.")
L("zy.hud.note.msg.no_consent", "PACT REQUEST SENT · WAIT FOR THEIR OK", "DEMANDE DE PACTE ENVOYÉE · ATTENDS SON ACCORD")
L("zy.badge.seal.life", "§c▸ Life §8│ §7a wound taken by one bearer is §fsplit§7 between the bearers that receive (30 % of the hit at tier 0, 65 % at tier 7), and the wounded one is healed by as much. Ally on GIVES, monsters on RECEIVES: you shield your friends.",
  "§c▸ Vie §8│ §7une blessure subie par un porteur est §frépartie§7 entre les porteurs qui reçoivent (30 % du coup au palier 0, 65 % au palier 7), et le blessé en est soigné d'autant. Allié en DONNE, monstres en REÇOIT : tu protèges tes amis.")
L("zy.badge.seals.t01", "§b§lTIERS 0-1\n§f§5Siphon §8→ §7feeds + regenerates you\n§f§cLife §8→ §7wounds split 30→65 %, the wounded is healed\n§f§6Relay §8→ §7repeater ×1.5 (T5 hub ×2)",
  "§b§lPALIERS 0-1\n§f§5Siphon §8→ §7te nourrit + régénère\n§f§cVie §8→ §7blessures réparties 30→65 %, le blessé est soigné\n§f§6Relais §8→ §7répéteur ×1,5 (P5 hub ×2)")
L("zy.badge.sync.events", "§e▸ PROTOCOL Ω §8│ §7Rare at first (about every 3 min at tier 0), more frequent with each seal you unlock (about every minute at tier 7): a gold node (Signal Spike, touch it: +Resonance +Flux) or, from tier 3, a red node (Omega Intrusion, touch it within 10 s or it burns).",
  "§e▸ PROTOCOLE Ω §8│ §7Rare au début (environ toutes les 3 min au palier 0), plus fréquent à chaque sceau débloqué (environ chaque minute au palier 7) : un nœud doré (Pic de signal, touche-le : +Résonance +Flux) ou, dès le palier 3, un nœud rouge (Intrusion Oméga, touche-le sous 10 s sinon il grille).")
L("zy.cfg.k6", "▸ 3rd key: tap = Siphon ⇄ last seal · hold = link view (look at a bearer: wheel = link mode, primary key = seal option)",
  "▸ 3e touche : appui = Siphon ⇄ dernier sceau · maintien = vue de liaison (regarde un porteur : molette = mode du lien, touche principale = option du sceau)")
L("zy.badge.seal.essence", "§e▸ Essence, tier 5 §8│ §7you borrow the bearers' armor and speed. Tier 6: a little strength (max +2) and health. Tier 7: their traits.",
  "§e▸ Essence, palier 5 §8│ §7tu empruntes l'armure et la vitesse des porteurs. Palier 6 : un peu de force (+2 max) et de vie. Palier 7 : leurs traits.")
sw = os.path.join(P, "swap.json"); so = jl(sw)
so["name"] = T("zy.power.console.name"); so["description"] = T("zy.power.console.desc")
for b in so.get("badges", []):
    k = b.get("text", {}).get("translate")
    if k in EN: b["text"]["fallback"] = EN[k]
jd(sw, so)
L("zy.badge.hud.zones", "§d§lSCREEN ZONES\n§fTop centre §8→ §7notifications\n§fTop left §8→ §7nodes · relays · signal %\n§fUnder the crosshair §8→ §7dial label, link card (hold V)\n§f/trigger zy.cfg set 1 §8→ §7HUD on/off",
  "§d§lZONES DE L'ÉCRAN\n§fHaut centre §8→ §7notifications\n§fHaut gauche §8→ §7nœuds · relais · signal %\n§fSous le viseur §8→ §7nom du cadran, carte de lien (maintiens V)\n§f/trigger zy.cfg set 1 §8→ §7HUD on/off")
DEAD = ("zy.link.in", "zy.link.out", "zy.link.hint", "zy.link.fixed", "zy.hud.note.msg.consent_ask", "zy.hud.note.msg.leaving", "zy.hud.note.msg.left")
for lang, d_ in (("en_us", EN), ("fr_fr", FR)):
    p = os.path.join(LANG, f"{lang}.json"); d = jl(p); d.update(d_)
    for k in DEAD: d.pop(k, None)
    d = {k: v for k, v in d.items() if not k.startswith(("zy.hud.con.", "zy.con."))}
    jd(p, d)

# plate width of the changed note (93)
WID = jl(os.path.join(SP, "term_widths.json"))
def tw(s): return sum(WID.get(c, 6) for c in re.sub(r"§.", "", s))
w93 = max(tw(EN["zy.hud.note.msg.no_consent"]), tw(FR["zy.hud.note.msg.no_consent"])) + 13
pl = os.path.join(F, "hud", "plate_lookup.mcfunction"); s = open(pl, encoding="utf-8").read()
s = re.sub(r"(execute if score @s zy\.note matches 93 run return run scoreboard players set #pw zy\.tmp )(\d)\d+", lambda m: f"{m.group(1)}{m.group(2)}{w93:03d}", s)
open(pl, "w", encoding="utf-8", newline="\n").write(s)
print("rework ok · card entries", len(card), "· note 93 width", w93)
