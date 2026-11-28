# ZyoN — full-duplex links: every bearer keeps its own IN (bearer -> network) and OUT (network -> bearer) level, 0..4.
# Aim at one of your bearers while holding V: wheel = IN, sneak + wheel = OUT. A link card shows the levels;
# cable pulses follow them. Replaces the per-type globals p0 (siphon flow), p2 (life share), p13/p14 per link. Re-runnable.
import json, os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function")
LANG = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy", "lang")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def sub(p, a, b, count=1):
    s = rd(p)
    if b in s and a not in s: return
    assert a in s, (p, a[:70]); wr(p, s.replace(a, b, count))
USE_IN, USE_OUT = {0, 1, 4, 6}, {1, 3, 4, 5, 8}

# ---------------------------------------------------------------- defaults / reset
sub("seal/wear.mcfunction", "scoreboard players remove @s zy.integ 1\n",
    "scoreboard players remove @s zy.integ 1\nexecute unless score @s zy.lin matches 0.. run scoreboard players set @s zy.lin 4\nexecute unless score @s zy.lout matches 0.. run scoreboard players set @s zy.lout 4\n")
s = rd("seal/apply.mcfunction")
if "zy.lin" not in s:
    wr("seal/apply.mcfunction", s.rstrip("\n") + "\nexecute as @e[tag=zy.tgt,limit=1] unless score @s zy.lin matches 0.. run scoreboard players set @s zy.lin 4\nexecute as @e[tag=zy.tgt,limit=1] unless score @s zy.lout matches 0.. run scoreboard players set @s zy.lout 4\n")
s = rd("seal/clear.mcfunction")
if "zy.lin" not in s: wr("seal/clear.mcfunction", s.rstrip("\n") + "\nscoreboard players reset @s zy.lin\nscoreboard players reset @s zy.lout\n")

# ---------------------------------------------------------------- seal logic reads the link
sub("type/siphon/second.mcfunction", "scoreboard players operation #k zy.tmp = @a[tag=zy.cur,limit=1] zy.p0", "scoreboard players operation #k zy.tmp = @s zy.lin")
sub("type/life/spread.mcfunction", "scoreboard players operation #k zy.tmp = @a[tag=zy.cur,limit=1] zy.p2", "scoreboard players operation #k zy.tmp = @s zy.lin")
sub("type/life/receive.mcfunction", "scoreboard players operation #a zy.tmp /= #100 zy.tmp\n",
    "scoreboard players operation #a zy.tmp /= #100 zy.tmp\nscoreboard players operation #a zy.tmp *= @s zy.lout\nscoreboard players operation #a zy.tmp /= #k4 zy.tmp\n")
s = rd("type/essence/read.mcfunction")
if "zy.lin" not in s:
    s = re.sub(r"(scoreboard players operation #(arm|spd|atk|hp) zy\.tmp \+= #x zy\.tmp)",
               r"scoreboard players operation #x zy.tmp *= @s zy.lin\nscoreboard players operation #x zy.tmp /= #k4 zy.tmp\n\1", s)
    wr("type/essence/read.mcfunction", s)
s = rd("type/alteration/second.mcfunction")
if "zy.lin=1.." not in s:
    s = s.replace("if entity @e[tag=zy.mine,tag=zy.s4,nbt=", "if entity @e[tag=zy.mine,tag=zy.s4,scores={zy.lin=1..},nbt=")
    s = s.replace("effect give @e[tag=zy.mine,tag=zy.s4,tag=!zy.resist]", "effect give @e[tag=zy.mine,tag=zy.s4,tag=!zy.resist,scores={zy.lout=1..}]")
    wr("type/alteration/second.mcfunction", s)
s = rd("core/half.mcfunction")
s = s.replace("@e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist]", "@e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.lout=1..}]") if "zy.lout" not in s else s
wr("core/half.mcfunction", s)
s = rd("core/second.mcfunction")
if "zy.lout" not in s:
    s = s.replace("execute if score @s zy.p13 matches 0 as @e[tag=zy.mine,tag=zy.s5] run function zy:type/perception/erase",
                  "execute if score @s zy.p13 matches 0 as @e[tag=zy.mine,tag=zy.s5,scores={zy.lout=1..}] run function zy:type/perception/erase\n"
                  "execute as @e[tag=zy.mine,tag=zy.s5,tag=zy.ghosted,scores={zy.lout=0}] run function zy:type/perception/clean")
    s = s.replace("as @e[tag=zy.mine,tag=zy.s8,tag=!zy.resist] run function zy:type/perception/reveal",
                  "as @e[tag=zy.mine,tag=zy.s8,tag=!zy.resist,scores={zy.lout=1..}] run function zy:type/perception/reveal")
    wr("core/second.mcfunction", s)
sub("core/upkeep.mcfunction", "execute if score @s zy.p13 matches 0 run scoreboard players operation #c zy.tmp *= #k5 zy.tmp",
    "execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5,scores={zy.lout=1..}]\nexecute if score @s zy.p13 matches 0 run scoreboard players operation #c zy.tmp *= #k5 zy.tmp")

# ---------------------------------------------------------------- aiming at a link while the console is open
W("link/aim.mcfunction", [
    "# every tick from core/tick: while V is held (console open), find the own bearer in sight",
    "tag @e[tag=zy.lsel] remove zy.lsel",
    "scoreboard players set @s zy.lcard 0",
    "execute unless score @s zy.con matches 1 run return 0",
    "scoreboard players set #ray zy.tmp 0",
    "execute anchored eyes positioned ^ ^ ^0.6 run function zy:link/step",
    "execute unless entity @e[tag=zy.lsel,limit=1] run return 0",
    "scoreboard players set @s zy.lcard 1",
    "execute as @e[tag=zy.lsel,limit=1] run function zy:link/read",
    "scoreboard players operation @s zy.lct = #lt zy.tmp",
    "scoreboard players operation @s zy.lci = #li zy.tmp",
    "scoreboard players operation @s zy.lco = #lo zy.tmp",
    "execute if score #g4 zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,1.0,1.0],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 6 force @s"])
W("link/step.mcfunction", [
    "scoreboard players add #ray zy.tmp 1",
    "execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[tag=zy.owned,tag=!zy.cur,dx=0,dy=0,dz=0,sort=nearest,limit=1] run tag @s add zy.lsel",
    "execute if entity @e[tag=zy.lsel,limit=1] run return 1",
    "execute unless block ~ ~ ~ #minecraft:replaceable run return 0",
    "execute if score #ray zy.tmp matches ..64 positioned ^ ^ ^0.5 run function zy:link/step"])
read = ["scoreboard players set #lt zy.tmp 9"] + [f"execute if entity @s[tag=zy.s{k}] run scoreboard players set #lt zy.tmp {k}" for k in (8, 7, 6, 5, 4, 3, 2, 1, 0)] + [
    "scoreboard players operation #li zy.tmp = @s zy.lin", "scoreboard players operation #lo zy.tmp = @s zy.lout"]
W("link/read.mcfunction", read)
for name, d in (("up", 1), ("down", -1)):
    W(f"link/{name}.mcfunction", [
        f"# wheel {name}: IN, or OUT while sneaking, on the link in sight",
        "execute if predicate zy:sneaking as @e[tag=zy.lsel,limit=1] run " + (f"scoreboard players add @s zy.lout 1" if d > 0 else "scoreboard players remove @s zy.lout 1"),
        "execute unless predicate zy:sneaking as @e[tag=zy.lsel,limit=1] run " + (f"scoreboard players add @s zy.lin 1" if d > 0 else "scoreboard players remove @s zy.lin 1"),
        "execute as @e[tag=zy.lsel,limit=1] if score @s zy.lin matches 5.. run scoreboard players set @s zy.lin 4",
        "execute as @e[tag=zy.lsel,limit=1] if score @s zy.lin matches ..-1 run scoreboard players set @s zy.lin 0",
        "execute as @e[tag=zy.lsel,limit=1] if score @s zy.lout matches 5.. run scoreboard players set @s zy.lout 4",
        "execute as @e[tag=zy.lsel,limit=1] if score @s zy.lout matches ..-1 run scoreboard players set @s zy.lout 0",
        f"playsound zy:ui.tick player @s ~ ~ ~ 0.5 {1.5 if d > 0 else 1.1}"])
for f, nm in (("rcon/prev.mcfunction", "up"), ("rcon/next.mcfunction", "down")):
    s = rd(f)
    if "zy:link/" not in s: wr(f, f"execute if entity @e[tag=zy.lsel,limit=1] run return run function zy:link/{nm}\n" + s)
s = rd("rcon/release.mcfunction")
if "zy.lsel" not in s: wr("rcon/release.mcfunction", s.rstrip("\n") + "\ntag @e[tag=zy.lsel] remove zy.lsel\nscoreboard players set @s zy.lcard 0\n")
sub("core/tick.mcfunction", "function zy:network/flow\n", "function zy:network/flow\nfunction zy:link/aim\n")

# ---------------------------------------------------------------- cable pulses follow IN / OUT
s = rd("network/flow_col.mcfunction")
if "#ein" not in s:
    s = s.replace("execute if entity @s[tag=zy.s1] run scoreboard players set #dir zy.tmp 2\nexecute if entity @s[tag=zy.s0] run scoreboard players set #dir zy.tmp 1\n", "")
    add = ["scoreboard players set #ein zy.tmp 0", "scoreboard players set #eout zy.tmp 0"]
    add += [f"execute if entity @s[tag=zy.s{k}] run scoreboard players operation #ein zy.tmp > @s zy.lin" for k in sorted(USE_IN)]
    add += [f"execute if entity @s[tag=zy.s{k}] run scoreboard players operation #eout zy.tmp > @s zy.lout" for k in sorted(USE_OUT)]
    add += ["execute if score #ein zy.tmp matches 1.. run scoreboard players set #dir zy.tmp 1",
            "execute if score #eout zy.tmp matches 1.. run scoreboard players set #dir zy.tmp 0",
            "execute if score #ein zy.tmp matches 1.. if score #eout zy.tmp matches 1.. run scoreboard players set #dir zy.tmp 2",
            "# both channels closed on a seal that uses them: link paused, no pulse",
            "execute if score #ein zy.tmp matches 0 if score #eout zy.tmp matches 0 unless entity @s[tag=zy.s2] unless entity @s[tag=zy.s7] run scoreboard players set #fl zy.tmp 1",
            "scoreboard players operation #lv zy.tmp = #ein zy.tmp", "scoreboard players operation #lv zy.tmp > #eout zy.tmp"]
    add += [f'execute if score #lv zy.tmp matches {v} run data modify storage zy:m f.s set value "{0.55 + 0.15 * v:.2f}"' for v in range(1, 5)]
    s = s.rstrip("\n") + "\n" + "\n".join(add) + "\n"
    wr("network/flow_col.mcfunction", s)

# ---------------------------------------------------------------- objectives
lp = os.path.join(F, "load.mcfunction"); s = open(lp, encoding="utf-8").read()
for o in ("zy.lin", "zy.lout", "zy.lcard", "zy.lct", "zy.lci", "zy.lco"):
    if f"add {o} " not in s: s = s.replace("scoreboard objectives add zy.leave dummy", f"scoreboard objectives add zy.leave dummy\nscoreboard objectives add {o} dummy", 1)
open(lp, "w", encoding="utf-8", newline="\n").write(s)

# ---------------------------------------------------------------- link card (subtitle bar, under the crosshair)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
L("zy.link.in", " IN ", " ENTRÉE ")
L("zy.link.out", " OUT ", " SORTIE ")
L("zy.link.hint", "WHEEL: IN · SNEAK+WHEEL: OUT", "MOLETTE : ENTRÉE · ACCROUPI+MOLETTE : SORTIE")
L("zy.link.fixed", " NO CHANNEL · USE THE CONSOLE", " PAS DE CANAL · VOIR LA CONSOLE")
SEAL = {0: ("siphon", "#a569f0"), 1: ("life", "#f04048"), 2: ("relay", "#ff9628"), 3: ("momentum", "#409cff"), 4: ("alteration", "#60dc60"),
        5: ("erase", "#dce4ff"), 6: ("essence", "#ffc838"), 7: ("anchor", "#e850e8"), 8: ("reveal", "#40e8e8")}
def sc(obj, v): return {"type": "apoli:scoreboard", "objective": obj, "comparison": "==", "compare_to": v}
def cnd(*c): return {"type": "apoli:and", "conditions": [sc("zy.lcard", 1)] + list(c)}
def type_in(obj, vals): return {"type": "apoli:or", "conditions": [sc(obj, v) for v in vals]}
entries = []
for k, (name, col) in SEAL.items():
    entries.append({"text": {"text": "", "extra": [{"text": "◆ ", "font": "zy:term", "color": col}, {"translate": f"zy.hud.dial.{name}", "fallback": name.upper(), "font": "zy:term", "color": col}]},
                    "condition": cnd(sc("zy.lct", k)), "_zy_link": 1})
bars = lambda v: "▰" * v + "▱" * (4 - v)
for v in range(5):
    entries.append({"text": {"text": "", "extra": [{"translate": "zy.link.in", "fallback": EN["zy.link.in"], "font": "zy:term", "color": "#9aa4b8"}, {"text": bars(v), "font": "zy:term", "color": "#5ae6ff"}]},
                    "condition": cnd(sc("zy.lci", v), type_in("zy.lct", sorted(USE_IN))), "_zy_link": 1})
for v in range(5):
    entries.append({"text": {"text": "", "extra": [{"translate": "zy.link.out", "fallback": EN["zy.link.out"], "font": "zy:term", "color": "#9aa4b8"}, {"text": bars(v), "font": "zy:term", "color": "#ffc040"}]},
                    "condition": cnd(sc("zy.lco", v), type_in("zy.lct", sorted(USE_OUT))), "_zy_link": 1})
entries.append({"text": {"translate": "zy.link.fixed", "fallback": EN["zy.link.fixed"], "font": "zy:term", "color": "#5a6478"}, "condition": cnd(type_in("zy.lct", [2, 7])), "_zy_link": 1})
tp = os.path.join(D, "powers", "hud", "text.json"); tj = json.load(open(tp, encoding="utf-8"))
sub_bar = [a for a in tj["entity_action"]["actions"] if a.get("bar") == "subtitle"][0]
sub_bar["text"] = [e for e in sub_bar["text"] if not e.get("_zy_link") and "zy.link." not in json.dumps(e) and '"zy.lcard"' not in json.dumps(e)]
for e in entries: e.pop("_zy_link", None)
sub_bar["text"] += entries
json.dump(tj, open(tp, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
# second line of the card (hint) in the actionbar bar, only while a link is in sight
ab = [a for a in tj["entity_action"]["actions"] if a.get("bar") == "actionbar"]
if not ab:
    tj["entity_action"]["actions"].append({"type": "apoli:text", "bar": "actionbar", "text": []}); ab = [tj["entity_action"]["actions"][-1]]
ab[0]["text"] = [e for e in ab[0]["text"] if "zy.link.hint" not in json.dumps(e)] + [
    {"text": {"translate": "zy.link.hint", "fallback": EN["zy.link.hint"], "font": "zy:term", "color": "#7a8498"}, "condition": cnd(type_in("zy.lct", [0, 1, 3, 4, 5, 6, 8]))}]
json.dump(tj, open(tp, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)

# ---------------------------------------------------------------- texts
L("zy.badge.network.duplex",
  "§b§lLINKS · FULL DUPLEX\n§fEvery bearer has its own two channels:\n§b IN §8→ §7what it sends into your network (drain, wounds, effects, stats)\n§6 OUT §8→ §7what your network sends to it (wounds, effects, pull, erase, reveal)\n§fHold V and look at a bearer §8→ §7its link card\n§fWheel §8→ §7IN · §fSneak + wheel §8→ §7OUT (0 to 4)\n§8Both at 0: the link is paused (pulses stop).",
  "§b§lLIENS · FULL DUPLEX\n§fChaque porteur a ses deux canaux :\n§b ENTRÉE §8→ §7ce qu'il envoie dans ton réseau (drain, blessures, effets, stats)\n§6 SORTIE §8→ §7ce que ton réseau lui envoie (blessures, effets, attraction, effacement, révélation)\n§fMaintiens V et regarde un porteur §8→ §7sa carte de lien\n§fMolette §8→ §7ENTRÉE · §fAccroupi + molette §8→ §7SORTIE (0 à 4)\n§8Les deux à 0 : le lien est en pause (plus d'impulsions).")
lp = os.path.join(D, "powers", "lore", "network.json"); lo = json.load(open(lp, encoding="utf-8"))
lo["badges"] = [b for b in lo.get("badges", []) if "zy.badge.network.duplex" not in json.dumps(b)]
lo["badges"].insert(0, {"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/key.png", "fallback": "origins:textures/gui/badge/isaacfanta/active.png",
                        "text": {"translate": "zy.badge.network.duplex", "fallback": EN["zy.badge.network.duplex"]}})
json.dump(lo, open(lp, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
for lang, d_ in (("en_us", EN), ("fr_fr", FR)):
    p = os.path.join(LANG, f"{lang}.json"); d = json.load(open(p, encoding="utf-8")); d.update(d_)
    json.dump(d, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print("duplex ok")
