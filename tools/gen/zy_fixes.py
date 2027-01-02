# ZyoN — test feedback fixes (run AFTER zy_list.py, before zy_doc.py; re-runnable, idempotent).
#  4. Sync drift is no longer a 10 s countdown: it becomes a rare random event (core/drift_roll).
#  5. One cleanup when the origin is lost or replaced (origin/cleanup, called at the end of origin/wipe).
#  6. Aim point marker for offset / tilted cameras (Punchy, shoulder cams): aim/dot, toggle /trigger zy.cfg set 9.
#  7. Performance: cheaper hot paths (emitter/tier, multi/react/tp, tick sweep), particles respect the client's
#     particle setting (force -> normal when no viewer is named).
#  2. zy.cfg is only served to ZyoN players (cfg/run returns for anyone else).
import os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s):
    os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True)
    open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
done = []
def patch(p, old, new, marker):
    s = rd(p)
    if marker in s: return
    assert old in s, (p, old)
    wr(p, s.replace(old, new, 1)); done.append(p)
def after(p, anchor, line):
    s = rd(p)
    if line in s: return
    assert anchor in s, (p, anchor)
    wr(p, s.replace(anchor, anchor + "\n" + line, 1)); done.append(p)

# ------------------------------------------------------------------ scores
LOAD = ["# zy.drf : 1 pendant une Dérive de Sync (déclenchée au hasard, voir core/drift_roll).",
        "scoreboard objectives add zy.drf dummy",
        "# zy.dcd : secondes de répit après une Dérive (aucune nouvelle Dérive avant 0).",
        "scoreboard objectives add zy.dcd dummy",
        "# zy.dtm : durée en secondes de la Dérive en cours.",
        "scoreboard objectives add zy.dtm dummy",
        "# zy.adot : point de visée (1 = masqué, sinon affiché pendant la visée).",
        "scoreboard objectives add zy.adot dummy"]
s = rd("load.mcfunction")
for l in LOAD:
    if l.startswith("scoreboard") and l not in s:
        s = s.rstrip("\n") + "\n" + l + "\n"; done.append("load")
wr("load.mcfunction", s)

# ------------------------------------------------------------------ 4. rare random drift
OLD = ("execute if score @s zy.sync matches 1.. run scoreboard players set @s zy.idle 0\n"
       "execute if score @s zy.sync matches 0 run scoreboard players add @s zy.idle 1\n"
       "execute if score @s zy.idle matches 10.. run function zy:core/drift\n"
       "scoreboard players set #idle zy.tmp 0\n"
       "execute if score @s zy.idle matches 10.. run scoreboard players set #idle zy.tmp 1")
NEW = ("execute if score @s zy.sync matches 1.. if score @s zy.drf matches 1 run scoreboard players set @s zy.dcd 180\n"
       "execute if score @s zy.sync matches 1.. run scoreboard players set @s zy.drf 0\n"
       "execute if score @s zy.sync matches 1.. run scoreboard players set @s zy.idle 0\n"
       "execute if score @s zy.sync matches 0 run scoreboard players add @s zy.idle 1\n"
       "execute if score @s zy.dcd matches 1.. run scoreboard players remove @s zy.dcd 1\n"
       "execute unless score @s zy.drf matches 1 if score @s zy.idle matches 60.. unless score @s zy.dcd matches 1.. run function zy:core/drift_roll\n"
       "execute if score @s zy.drf matches 1 run function zy:core/drift\n"
       "scoreboard players set #idle zy.tmp 0\n"
       "execute if score @s zy.drf matches 1 run scoreboard players set #idle zy.tmp 1")
patch("core/pressure.mcfunction", OLD, NEW, "zy:core/drift_roll")
W("core/drift_roll.mcfunction", [
    "# one roll every 20 s once Sync has been at 0 for a minute: 1 chance in 6",
    "scoreboard players operation #dr zy.tmp = @s zy.idle",
    "scoreboard players operation #dr zy.tmp %= #k20 zy.tmp",
    "execute unless score #dr zy.tmp matches 0 run return 0",
    "execute store result score #dr zy.tmp run random value 1..6",
    "execute unless score #dr zy.tmp matches 1 run return 0",
    "scoreboard players set @s zy.drf 1",
    "scoreboard players set @s zy.dtm 0",
    "function zy:msg/drift"])
patch("core/drift.mcfunction",
      "execute if score @s zy.idle matches 10 run function zy:msg/drift\n"
      "execute if score @s zy.idle matches 40 run function zy:msg/drift",
      "scoreboard players add @s zy.dtm 1\n"
      "execute if score @s zy.dtm matches 30 run function zy:msg/drift", "zy.dtm")
W("hud/chrono/drift.mcfunction", [
    "execute unless score @s zy.drf matches 1 run return 0",
    "scoreboard players set #ct zy.tmp 10", "scoreboard players set #cm zy.tmp 10", "scoreboard players set #cn zy.tmp 20",
    "scoreboard players set #cr zy.tmp 0", "scoreboard players set #cc zy.tmp 12", "scoreboard players set #cu zy.tmp 1",
    "scoreboard players set #ck zy.tmp 0", "function zy:hud/chrono/enc", "return 1"])
after("core/death.mcfunction", "scoreboard players set @s zy.idle 0", "scoreboard players set @s zy.drf 0")

# ------------------------------------------------------------------ 5. origin cleanup
BEARER = ["i0", "i1", "o1", "i3", "o3", "i4", "o4", "o5", "i6", "mm", "xs", "xg", "mg", "lin", "lout",
          "tpk", "tpt", "tpx", "tpy", "tpz", "rvt", "leave", "evp"]
OWNER = ["ctd", "ctday", "ctp", "fsh", "gld", "hkp", "hku", "la0", "la1", "la2", "lb0", "lb1", "lb2", "lcard", "lci",
         "lco", "lct", "lheal", "lmd", "lop", "lpk", "lpu", "lsi", "lsn", "mate", "mid", "mgp", "mpage", "mprev", "mtier",
         "mva", "mvb", "mvh", "mvm", "mvs", "nage", "nlast", "ovf", "prof", "qplt", "qplw", "qringa", "qringe", "qringm",
         "qtla", "qtle", "qtlm", "qtune", "rtg", "sling", "stol", "tch", "tin", "tmode", "tout", "tsel",
         "drf", "dcd", "dtm", "adot"] + [f"pf{n}" for n in list(range(10, 19)) + list(range(20, 29)) + list(range(30, 39))]
TAGS = ["zy.bfight", "zy.bme", "zy.ctm", "zy.far", "zy.fxt", "zy.mfx", "zy.mountme", "zy.pcand", "zy.pme", "zy.pactme",
        "zy.rcs", "zy.slingme", "zy.lsel", "zy.tun", "zy.trn", "zy.viapkt", "zy.viarel"] + \
       [f"zy.fxp{n}" for n in range(9)] + [f"zy.hb{n}" for n in (1, 2, 4, 8, 16, 32, 64, 128)]
W("origin/cleanup.mcfunction", [
    "# links of other players that point to this ZyoN (pact, pending request, lasting bond, partner)",
    "execute if score @s zy.pid matches 1.. run scoreboard players operation #cp zy.tmp = @s zy.pid",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.trust = #cp zy.tmp run scoreboard players reset @s zy.trust",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.req = #cp zy.tmp run scoreboard players reset @s zy.req",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.lbo = #cp zy.tmp run scoreboard players reset @s zy.lbl",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.lbo = #cp zy.tmp run scoreboard players reset @s zy.lres",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.lbo = #cp zy.tmp run scoreboard players reset @s zy.lbo",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.mate = #cp zy.tmp run scoreboard players reset @s zy.mid",
    "execute if score @s zy.pid matches 1.. as @a if score @s zy.mate = #cp zy.tmp run scoreboard players reset @s zy.mate",
    "scoreboard players reset @s zy.pid",
    "# the operator's own scores"] +
    [f"scoreboard players reset @s zy.{o}" for o in OWNER] +
    ["# a player nobody has sealed: bearer-side scores and modifiers too"] +
    [f"execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.{o}" for o in BEARER] +
    ["execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.armor modifier remove zy:tx_armor",
     "execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.attack_damage modifier remove zy:tx_attack",
     "execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.max_health modifier remove zy:tx_health",
     "execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_drain",
     "attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_gain",
     "# transient tags"] +
    [f"tag @s remove {t}" for t in TAGS] +
    ["title @s actionbar \"\""])
s = rd("origin/wipe.mcfunction")
if "function zy:origin/cleanup" not in s:
    wr("origin/wipe.mcfunction", s.rstrip("\n") + "\nfunction zy:origin/cleanup\n"); done.append("origin/wipe")

# ------------------------------------------------------------------ 6. aim point for offset cameras (no Punchy dependency)
W("aim/dot.mcfunction", [
    "# as the ZyoN, while aiming (charged hand or Emitter in the main hand), every 2 ticks: shows only to them",
    "# where the server ray really lands. With a shoulder / tilted camera the crosshair no longer matches it.",
    "scoreboard players operation #dp zy.tmp = #t zy.t",
    "scoreboard players operation #dp zy.tmp %= #2 zy.tmp",
    "execute if score #dp zy.tmp matches 1 run return 0",
    "scoreboard players set #dr zy.tmp 0",
    "execute anchored eyes positioned ^ ^ ^0.5 run function zy:aim/dot_step"])
W("aim/dot_step.mcfunction", [
    "scoreboard players add #dr zy.tmp 1",
    "execute positioned ~-0.5 ~-0.5 ~-0.5 if entity @e[dx=0,dy=0,dz=0,tag=!zy.cur,type=!#zy:inert,limit=1] positioned ~0.5 ~0.5 ~0.5 run return run particle minecraft:dust{color:[0.35,0.95,1.0],scale:0.7} ~ ~ ~ 0 0 0 0 1 force @s",
    "execute unless block ~ ~ ~ #zy:see_through positioned ^ ^ ^-0.3 run return run particle minecraft:dust{color:[0.35,0.95,1.0],scale:0.7} ~ ~ ~ 0 0 0 0 1 force @s",
    "execute if score #dr zy.tmp matches ..63 positioned ^ ^ ^0.5 run function zy:aim/dot_step"])
after("core/tick.mcfunction", "function zy:link/aim",
      "execute unless score @s zy.adot matches 1 if score @s zy.charge matches 1.. run function zy:aim/dot\n"
      "execute unless score @s zy.adot matches 1 unless score @s zy.charge matches 1.. if score @s zy.mtier matches 1.. run function zy:aim/dot")
W("cfg/aim_dot.mcfunction", [
    "execute if score @s zy.adot matches 1 run scoreboard players set #a zy.tmp 0",
    "execute unless score @s zy.adot matches 1 run scoreboard players set #a zy.tmp 1",
    "scoreboard players operation @s zy.adot = #a zy.tmp",
    "execute if score @s zy.adot matches 1 run tellraw @s [{\"text\": \"◆ \", \"color\": \"aqua\"}, {\"translate\": \"zy.cfg.dot_off\", \"fallback\": \"Aim point hidden.\", \"color\": \"gray\"}]",
    "execute unless score @s zy.adot matches 1 run tellraw @s [{\"text\": \"◆ \", \"color\": \"aqua\"}, {\"translate\": \"zy.cfg.dot_on\", \"fallback\": \"Aim point shown while aiming (useful with a shoulder / tilted camera).\", \"color\": \"gray\"}]",
    "playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.6"])
s = rd("cfg/run.mcfunction")
G = "execute unless entity @s[tag=zy.z] run return run scoreboard players reset @s zy.cfg"
L9 = "execute if score @s zy.cfg matches 9 run function zy:cfg/aim_dot"
if L9 not in s:
    s = s.replace("scoreboard players set @s zy.cfg 0", L9 + "\nscoreboard players set @s zy.cfg 0", 1); done.append("cfg/run")
if not s.startswith(G):
    s = G + "\n" + s; done.append("cfg/run guard")
wr("cfg/run.mcfunction", s)
s = rd("cfg/help.mcfunction")
if "zy.cfg.k15" not in s:
    i = s.rstrip().rfind("]")
    s = s[:i] + ', "\\n", {"translate": "zy.cfg.k15", "fallback": "▸ Aim point (shoulder / tilted camera): /trigger zy.cfg set 9", "color": "gray"}' + s[i:]
    wr("cfg/help.mcfunction", s); done.append("cfg/help")

# ------------------------------------------------------------------ 7. performance
# emitter/tier runs twice a tick per ZyoN: 8 item tests -> 1 when no Emitter-like item is in either hand
# (zy_tuner drops every line naming zy.mtier and re-adds its own: the early exit is re-inserted on each pass)
after("emitter/tier.mcfunction", "scoreboard players set @s zy.etier 0",
      "execute unless items entity @s weapon.* minecraft:warped_fungus_on_a_stick run return run scoreboard players set @s zy.mtier 0")
# teleport watch (every sealed player, every tick): one NBT read of the player instead of three
patch("multi/react/tp.mcfunction",
      "execute store result score #x zy.tmp run data get entity @s Pos[0]\n"
      "execute store result score #y zy.tmp run data get entity @s Pos[1]\n"
      "execute store result score #z zy.tmp run data get entity @s Pos[2]",
      "data modify storage zy:m tp set from entity @s Pos\n"
      "execute store result score #x zy.tmp run data get storage zy:m tp[0]\n"
      "execute store result score #y zy.tmp run data get storage zy:m tp[1]\n"
      "execute store result score #z zy.tmp run data get storage zy:m tp[2]", "storage zy:m tp")
# the per-second orphan sweep of tick.mcfunction duplicated seal/check_owner (global_second, same tick, stricter)
s = rd("tick.mcfunction")
for l in ("scoreboard players operation #sw zy.tmp = #t zy.t\n", "scoreboard players operation #sw zy.tmp %= #k20 zy.tmp\n",
          "execute if score #sw zy.tmp matches 0 as @e[tag=zy.m] run function zy:core/sweep\n"):
    if l in s: s = s.replace(l, "", 1); done.append("tick sweep")
wr("tick.mcfunction", s)
# particles without a viewer list: "force" ignores the client's Particles setting and range (512 blocks);
# "normal" keeps vanilla behaviour (32 blocks, Minimal / Decreased honoured). Targeted UI markers ("force @s") stay.
RX = re.compile(r"^([^#\n]*particle [^\n]*?) force$", re.M)
np = 0
for root, _, files in os.walk(F):
    for fn in files:
        if not fn.endswith(".mcfunction"): continue
        p = os.path.join(root, fn); t = open(p, encoding="utf-8").read()
        t2, k = RX.subn(r"\1 normal", t)
        if k: open(p, "w", encoding="utf-8", newline="\n").write(t2); np += k
print("fixes applied:", len(set(done)), "patches,", np, "particles force->normal")
# core/sweep is no longer called by anything (see above): drop the dead file
sw = os.path.join(F, "core", "sweep.mcfunction")
if os.path.exists(sw): os.remove(sw); print("removed dead core/sweep")

# ------------------------------------------------------------------ 7b. performance, second pass
# rings riding their bearer: link check, seat (2 NBT reads) and hide/show every 5 ticks, staggered by uid;
# growing / settling rings and loose rings (following a player by tp) still run every tick
patch("ring/follow.mcfunction",
      "execute on vehicle run scoreboard players set #rid zy.tmp 1\n",
      "execute on vehicle run scoreboard players set #rid zy.tmp 1\n"
      "scoreboard players operation #rf zy.tmp = #t zy.t\n"
      "scoreboard players operation #rf zy.tmp += @s zy.uid\n"
      "scoreboard players operation #rf zy.tmp %= #k5 zy.tmp\n"
      "execute if score #rid zy.tmp matches 1 unless score #rf zy.tmp matches 0 unless score @s zy.age matches -20.. run return 0\n",
      "#rf zy.tmp")
# Life: one Health read per bearer per tick (read stores it); only a bearer that just took a share re-reads
after("type/life/read.mcfunction", "scoreboard players operation @s zy.dmg -= #h zy.tmp",
      "scoreboard players operation @s zy.hp = #h zy.tmp")
s = rd("type/life/tick.mcfunction")
L3 = "execute as @e[tag=zy.mine,tag=zy.s1] store result score @s zy.hp run data get entity @s Health 10\n"
if L3 in s: wr("type/life/tick.mcfunction", s.replace(L3, "", 1)); done.append("life/tick")
s = rd("type/life/receive.mcfunction")
RR = "execute store result score @s zy.hp run data get entity @s Health 10"
if RR not in s:
    wr("type/life/receive.mcfunction", s.rstrip("\n") + "\n" + RR + "\n"); done.append("life/receive")
# core/half: the Momentum pull/push tags are only ever put on players (type/momentum/pull): one player loop
# instead of ten scans of every entity (zy_sigils re-adds its ten lines each pass, they are folded again here)
s = rd("core/half.mcfunction")
CLR = ["tag @e[tag=zy.owned,tag=zy.mpull] remove zy.mpull", "tag @e[tag=zy.owned,tag=zy.mpush] remove zy.mpush"] + \
      [f"tag @e[tag=zy.owned,tag=zy.{t_}{i}] remove zy.{t_}{i}" for t_ in ("mp", "mq") for i in range(1, 5)]
UNT = "execute as @a[tag=zy.owned] run function zy:type/momentum/untag"
ls_ = [l for l in s.split("\n") if l not in CLR and l != UNT]
ls_.insert(0, UNT)  # always first: the tags must be cleared before momentum/drift sets them again
s2 = "\n".join(ls_)
# ZyoN gliding flag: no NBT read of the player unless elytra are worn
G0 = "execute store result score @s zy.gld if entity @s[nbt={FallFlying:1b}]"
G1 = ("scoreboard players set @s zy.gld 0\n"
      "execute if items entity @s armor.chest minecraft:elytra store result score @s zy.gld if entity @s[nbt={FallFlying:1b}]")
if G0 in s2 and G1 not in s2: s2 = s2.replace(G0, G1, 1)
if s2 != s: wr("core/half.mcfunction", s2); done.append("core/half")
W("type/momentum/untag.mcfunction", [f"tag @s remove zy.{t}" for t in ["mpull", "mpush"] + [f"{a}{i}" for a in ("mp", "mq") for i in range(1, 5)]])
print("perf pass 2 done")

# ------------------------------------------------------------------ 3. Life "isolated" = one-way (Chris, 09/12)
# a ZyoN in isolated mode (tag zy.iso, option zy.p3 = 1) still SENDS its wounds to the network but never RECEIVES
# a share (spread keeps excluding zy.iso from the receivers; receivers keep the 2 HP floor of life/safeguard)
patch("type/life/tick.mcfunction",
      "execute as @e[tag=zy.mine,tag=zy.s1,tag=!zy.iso,scores={zy.dmg=1..}] at @s run function zy:type/life/spread",
      "execute as @e[tag=zy.mine,tag=zy.s1,scores={zy.dmg=1..}] at @s run function zy:type/life/spread",
      "execute as @e[tag=zy.mine,tag=zy.s1,scores={zy.dmg=1..}] at @s run function zy:type/life/spread")
import json
LG = os.path.join(INST, "datapacks", "ZyoN", "assets", "zy", "lang")
TXT = {"zy.tune.you.1": ("YOU: SEND ONLY", "TOI : ENVOI SEUL")}
for fn, i in (("en_us.json", 0), ("fr_fr.json", 1)):
    p = os.path.join(LG, fn); d_ = json.load(open(p, encoding="utf-8"))
    for k, v in TXT.items(): d_[k] = v[i]
    pk = "zy.badge.console.params"
    if pk in d_:
        d_[pk] = d_[pk].replace("you linked / isolated", "you linked / send only").replace("toi lié / isolé", "toi lié / envoi seul")
    json.dump(d_, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
ENL = json.load(open(os.path.join(LG, "en_us.json"), encoding="utf-8"))
KEYS = ("zy.tune.you.1", "zy.badge.console.params")
def _sync(o):
    if isinstance(o, dict):
        if o.get("translate") in KEYS and "fallback" in o: o["fallback"] = ENL[o["translate"]]
        for v in o.values(): _sync(v)
    elif isinstance(o, list):
        for v in o: _sync(v)
PW = os.path.join(D, "powers")
for root, _, files in os.walk(PW):
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f); o = json.load(open(p, encoding="utf-8")); b = json.dumps(o); _sync(o)
            if json.dumps(o) != b: json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print("life one-way applied")

# ------------------------------------------------------------------ 1. origin icon (Chris, 11/12): a plain 16 px icon
# The origin's icon (tipped_arrow, custom_model_data 7150) used the model zy:item/origin_frame, a leftover of the old
# Origins screen: it drew the whole 352x368 neon page frame, scaled x4 and shifted (+65, -68), wherever the icon is drawn.
# Origins 1.55 draws icons in its grid too, so an empty ZyoN frame covered the bottom-left of the origin grid. The page
# itself is dressed by custom_gui (textures/gui/origin/*), so the icon becomes the animated emblem, like any item.
RPA = os.path.join(INST, "datapacks", "ZyoN", "assets", "zy")
OF = os.path.join(RPA, "models", "item", "origin_frame.json")
json.dump({"parent": "minecraft:item/generated", "textures": {"layer0": "zy:item/blank", "layer1": "zy:item/emblem"}},
          open(OF, "w", encoding="utf-8", newline="\n"), indent=2)
OT = os.path.join(RPA, "textures", "item", "origin_frame.png")
if os.path.exists(OT): os.remove(OT); print("removed the old origin_frame texture")
print("origin icon: plain emblem")

# beta.6 : description de l'origine plus mystérieuse (pas de fiche ROLE / TYPE / THREAT)
DESC = ("§7Circles of light open beneath the living.\n§7Threads run between them. Something listens on the other end.\n\n"
        "§8» §7What one feels, the circle remembers.\n§8» §7Nothing mends alone.\n§8» §7To stop is to fade.",
        "§7Des cercles de lumière s'ouvrent sous les vivants.\n§7Des fils courent entre eux. Quelque chose écoute, à l'autre bout.\n\n"
        "§8» §7Ce que l'un ressent, le cercle s'en souvient.\n§8» §7Rien ne guérit seul.\n§8» §7S'arrêter, c'est s'éteindre.")
for fn, i in (("en_us.json", 0), ("fr_fr.json", 1)):
    p = os.path.join(LG, fn); d_ = json.load(open(p, encoding="utf-8")); d_["zy.origin.zyon.desc"] = DESC[i]
    json.dump(d_, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
ZJ = os.path.join(D, "origins", "zyon.json"); o = json.load(open(ZJ, encoding="utf-8"))
for e in o["description"]["extra"]:
    if e.get("translate") == "zy.origin.zyon.desc": e["fallback"] = DESC[0]
json.dump(o, open(ZJ, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print("origin description: mysterious")

# beta.7 : le cadre néon rouge et noir de la page ZyoN revient, mais par custom_gui et plus par l'icône.
# Jusqu'à la beta.4, l'icône (modèle origin_frame, ×4, décalé de -15 px) dessinait ce cadre 352×368 sur toute la fenêtre
# 176×182, au-dessus du fond, de la bordure et de la plaque de nom. On recompose exactement la même chose dans border.png
# (dessiné par Origins en 176×182, UV normalisés, donc la texture 2× tient pile) : bordure d'origine, plaque de nom à
# (10, 10), puis le cadre par-dessus. La plaque de nom devient transparente (elle est déjà dans la composition).
# Les sources restent dans tools/gen/assets/origin_page : la composition repart toujours d'elles (idempotent).
from PIL import Image
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "origin_page")
GUI = os.path.join(RPA, "textures", "gui", "origin")
up = lambda im: im.resize((im.width * 2, im.height * 2), Image.NEAREST)
cv = up(Image.open(os.path.join(SRC, "border_src.png")).convert("RGBA"))
cv.alpha_composite(Image.open(os.path.join(SRC, "frame_2x.png")).convert("RGBA").crop((0, 0, 352, 364)))
# Barre de titre : un seul habillage. L'ancienne plaque de nom (champ cyan à double filet) ne transparaît plus dans la case
# du nom du cadre : la case est remplie du même noir bleuté que le bloc des 3 barres rouges (une seule bande continue).
cv.paste((10, 16, 23, 255), (72, 30, 253, 63))
cv.save(os.path.join(GUI, "border.png"), optimize=True)
Image.new("RGBA", (150, 26), (0, 0, 0, 0)).save(os.path.join(GUI, "name_plate.png"), optimize=True)
# Les losanges rouges d'impact (dessinés par Origins à x+128, y+19) tombaient pile sur les 3 barres rouges du cadre :
# les barres du cadre font office d'indicateur, les losanges deviennent transparents (l'info-bulle « Menace » reste).
for n in ("none", "low", "medium", "high"):
    Image.new("RGBA", (28, 8), (0, 0, 0, 0)).save(os.path.join(GUI, "impact", n + ".png"), optimize=True)
print("origin page: neon frame restored through custom_gui")
