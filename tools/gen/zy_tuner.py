# ZyoN — beta.3 part 2 (run AFTER zy_rework.py; re-runnable on the instance packs):
#  * The Link Emitter held in the MAIN hand is the tuner: aim at one of your bearers, two gauges appear beside the
#    crosshair (IN on the left, arrows down to you; OUT on the right, arrows up to the bearer). Wheel = dose of the
#    selected gauge (0/25/50/75/100 %), right-click = next gauge (IN > OUT > OPTION), sneak + right-click = reset.
#    One short line under the reticle says what that dose does. Off-hand = launcher, unchanged. V = read-only view.
#  * Card drawn at real size: Apoli's subtitle bar is scaled x2, so the line uses a half-height font (zy:tune).
#  * Alteration rewritten: copies the bearer's real effects (any id, modded too) with their amplifier and remaining
#    duration scaled by IN x OUT, visible particles; the source keeps its own effect.
#  * Modded mobs: Siphon "dangerous" = can melee (attack_damage attribute), colossus = 100+ max health or #c:bosses;
#    the emitter packet only stops on living beings.
#  * /function zy:debug/gear gives the 4 emitters + 16 Sigilite shards.
import json, os, re, shutil
from PIL import Image, ImageDraw
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
R = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy"); LANG = os.path.join(R, "lang")

def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def sub(p, a, b):
    s = rd(p)
    if a not in s:
        assert b in s, (p, a[:80]); return
    wr(p, s.replace(a, b))
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
CUR = "@a[tag=zy.cur,limit=1]"

# ================================================================== objectives + effect categories
lp = os.path.join(F, "load.mcfunction"); s = open(lp, encoding="utf-8").read()
for o in ("zy.mtier", "zy.tsel", "zy.tin", "zy.tout", "zy.tch", "zy.tmode", "zy.qtune", "zy.lpk", "zy.lpu", "zy.lsi", "zy.lsn"):
    if f"add {o} " not in s: s = s.replace("scoreboard objectives add zy.lmd dummy", f"scoreboard objectives add zy.lmd dummy\nscoreboard objectives add {o} dummy", 1)
HARM = ["poison", "wither", "slowness", "weakness", "blindness", "hunger", "mining_fatigue", "nausea", "darkness", "levitation",
        "unluck", "glowing", "infested", "oozing", "weaving", "wind_charged"]
GOOD = ["speed", "strength", "regeneration", "resistance", "fire_resistance", "jump_boost", "water_breathing", "night_vision", "haste",
        "slow_falling", "absorption", "invisibility", "health_boost", "luck", "dolphins_grace", "conduit_power", "hero_of_the_village", "saturation"]
NEVER = ["bad_omen", "raid_omen", "trial_omen", "instant_health", "instant_damage"]
cat = ",".join([f'"minecraft:{e}":1' for e in HARM] + [f'"minecraft:{e}":2' for e in GOOD] + [f'"minecraft:{e}":3' for e in NEVER])
line = "data modify storage zy:alt cat set value {" + cat + "}"
s = re.sub(r"\ndata modify storage zy:alt cat set value \{[^\n]*", "", s)
s = re.sub(r"\nscoreboard players set #80 zy\.tmp 80(?=\n)", "", s)  # une seule ligne #80, même après plusieurs passages
s = s.rstrip("\n") + "\n" + line + "\nscoreboard players set #80 zy.tmp 80\n"
open(lp, "w", encoding="utf-8", newline="\n").write(s)

# ================================================================== Alteration: copy real effects, dosed by IN x OUT
W("type/alteration/second.mcfunction", [
    "# as the ZyoN, once per second: every bearer with IN > 0 shares the effects it really carries (any effect, modded too)",
    "# with every bearer whose OUT > 0. Copy = same amplifier, remaining time x IN/4 x OUT/4 (max 60 s), visible particles.",
    "# The source keeps its own effect. Effects given by other seals (hidden particles) are not shared.",
    "scoreboard players set #rel zy.tmp 0",
    "scoreboard players operation #amode zy.tmp = @s zy.p6",
    "execute if score @s zy.tier matches ..4 if score #amode zy.tmp matches 1 run return 0",
    "tag @e[tag=zy.mine,tag=zy.s4,tag=!zy.resist,scores={zy.lout=1..}] add zy.arx",
    "execute as @e[tag=zy.mine,tag=zy.s4,scores={zy.lin=1..}] run function zy:type/alteration/source",
    "tag @e[tag=zy.arx] remove zy.arx",
    "execute unless score @s zy.p6 matches 1 if score @s zy.tier matches 5.. if entity @e[tag=zy.mine,tag=zy.s4,tag=!zy.lit,predicate=zy:on_fire,scores={zy.lin=1..}] as @e[tag=zy.mine,tag=zy.s4,type=!player,predicate=!zy:on_fire,scores={zy.lout=1..}] run function zy:type/alteration/ignite"])
W("type/alteration/source.mcfunction", [
    "# as a bearer that sends (IN > 0)",
    "data modify storage zy:alt fx set from entity @s active_effects",
    "execute unless data storage zy:alt fx[0] run return 0",
    "scoreboard players operation #ain zy.tmp = @s zy.lin",
    "execute if score #rel zy.tmp matches 1 run scoreboard players set #ain zy.tmp 4",
    "tag @s add zy.asrc",
    "function zy:type/alteration/each",
    "tag @s remove zy.asrc"])
W("type/alteration/each.mcfunction", [
    "execute unless data storage zy:alt fx[0] run return 0",
    "data modify storage zy:alt e set from storage zy:alt fx[0]",
    "data remove storage zy:alt fx[0]",
    "execute unless data storage zy:alt e{show_particles:0b} run function zy:type/alteration/pick",
    "function zy:type/alteration/each"])
W("type/alteration/pick.mcfunction", [
    "# category: 1 harmful, 2 beneficial (tier 5+), 3 never, 0 unknown (modded: shared in ALL mode only)",
    "data modify storage zy:alt a set value {id:\"\",sec:0,amp:0}",
    "data modify storage zy:alt a.id set from storage zy:alt e.id",
    "scoreboard players set #cat zy.tmp 0",
    "function zy:type/alteration/cat with storage zy:alt a",
    "scoreboard players set #ok zy.tmp 0",
    "execute if score #cat zy.tmp matches 1 unless score #amode zy.tmp matches 1 run scoreboard players set #ok zy.tmp 1",
    f"execute if score #cat zy.tmp matches 2 unless score #amode zy.tmp matches 0 if score {CUR} zy.tier matches 5.. run scoreboard players set #ok zy.tmp 1",
    "execute if score #cat zy.tmp matches 0 if score #amode zy.tmp matches 2 run scoreboard players set #ok zy.tmp 1",
    "execute if score #ok zy.tmp matches 0 run return 0",
    "execute store result storage zy:alt a.amp int 1 run data get storage zy:alt e.amplifier",
    "execute store result score #dt zy.tmp run data get storage zy:alt e.duration",
    "execute if score #dt zy.tmp matches ..-1 run scoreboard players set #dt zy.tmp 200",
    "execute if score #dt zy.tmp matches 1201.. run scoreboard players set #dt zy.tmp 1200",
    "scoreboard players operation #dt zy.tmp *= #ain zy.tmp",
    "execute as @e[tag=zy.arx,tag=!zy.asrc] run function zy:type/alteration/give"])
W("type/alteration/cat.mcfunction", ["$execute store result score #cat zy.tmp run data get storage zy:alt cat.\"$(id)\""])
W("type/alteration/give.mcfunction", [
    "# as a receiver: seconds = ticks x IN/4 x OUT/4 / 20",
    "scoreboard players set #lo zy.tmp 4",
    "execute if score #rel zy.tmp matches 0 run scoreboard players operation #lo zy.tmp = @s zy.lout",
    "scoreboard players operation #t zy.tmp = #dt zy.tmp",
    "scoreboard players operation #t zy.tmp *= #lo zy.tmp",
    "scoreboard players operation #t zy.tmp /= #80 zy.tmp",
    "scoreboard players operation #t zy.tmp /= #k4 zy.tmp",
    "execute if score #t zy.tmp matches ..0 run return 0",
    "execute store result storage zy:alt a.sec int 1 run scoreboard players get #t zy.tmp",
    "function zy:type/alteration/apply with storage zy:alt a"])
W("type/alteration/apply.mcfunction", ["$effect give @s $(id) $(sec) $(amp)"])
W("type/alteration/release.mcfunction", [
    "# tier 7 shatter: the bearer's harmful effects burst onto every living being within 4 blocks (not you)",
    "scoreboard players set #rel zy.tmp 1",
    "scoreboard players set #amode zy.tmp 0",
    "execute positioned ~ ~ ~ as @e[distance=..4,tag=!zy.cur,type=!#zy:inert] if data entity @s Health run tag @s add zy.arx",
    "function zy:type/alteration/source",
    "tag @e[tag=zy.arx] remove zy.arx",
    "scoreboard players set #rel zy.tmp 0",
    "particle dust{color:[0.38,0.86,0.38],scale:1.6} ~ ~1 ~ 2 0.5 2 0 60 force",
    "playsound zy:seal.shatter player @a ~ ~ ~ 1 0.9"])

# ================================================================== modded mobs
for f in ("type/siphon/second.mcfunction", "link/val/siphon.mcfunction"):
    s = rd(f); v = "#g" if "siphon/second" in f else "#v1"
    s = s.replace(f"execute if entity @s[type=#zy:hostile] run scoreboard players set {v} zy.tmp 5",
                  f"execute if entity @s[type=#zy:hostile] run scoreboard players set {v} zy.tmp 5\n"
                  f"execute unless entity @s[type=player] if score {v} zy.tmp matches ..4 store success score #atk zy.tmp run attribute @s minecraft:generic.attack_damage base get\n"
                  f"execute unless entity @s[type=player] if score {v} zy.tmp matches ..4 if score #atk zy.tmp matches 1 run scoreboard players set {v} zy.tmp 5") \
        if "#atk" not in s else s
    s = s.replace(f"execute if entity @s[type=#zy:colossus] run scoreboard players set {v} zy.tmp 10",
                  f"execute if entity @s[type=#zy:colossus] run scoreboard players set {v} zy.tmp 10\n"
                  f"execute store result score #mhp zy.tmp run attribute @s minecraft:generic.max_health get\n"
                  f"execute unless entity @s[type=player] if score #mhp zy.tmp matches 100.. run scoreboard players set {v} zy.tmp 10") \
        if "#mhp" not in s else s
    wr(f, s)
cp = os.path.join(D, "tags", "entity_type", "colossus.json"); c = jl(cp)
if not any(isinstance(x, dict) for x in c["values"]): c["values"].append({"id": "#c:bosses", "required": False})
jd(cp, c)
sub("emitter/packet_step.mcfunction", "type=!#zy:inert,tag=!zy.pkt] unless score", "type=!#zy:inert,tag=!zy.pkt] if data entity @s Health unless score")

# ================================================================== emitter in the main hand = tuner
tier = rd("emitter/tier.mcfunction").split("\n")
# the custom_model_data alone identifies an Emitter (smithing and old debug copies may lack the custom_data marker)
tier = [l.replace(",minecraft:custom_data~{zy:{emitter:1}}", "") for l in tier if l and "zy.mtier" not in l]
tier += ["scoreboard players set @s zy.mtier 0"] + [
    f"execute if items entity @s weapon.mainhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data={7310 + n}] run scoreboard players set @s zy.mtier {n}" for n in range(1, 5)]
W("emitter/tier.mcfunction", tier)
s = rd("emitter/tick.mcfunction")
if "tune/click" not in s:
    s = s.replace("function zy:emitter/tier\n", "function zy:emitter/tier\n"
                  "# main hand = tuner: right-click picks the gauge, never throws\n"
                  "execute if score @s zy.mtier matches 1.. if score @s zy.use matches 1.. run function zy:tune/click\n"
                  "execute if score @s zy.mtier matches 1.. run scoreboard players set @s zy.use 0\n", 1)
wr("emitter/tick.mcfunction", s)
sub("link/step.mcfunction", "execute if score #ray zy.tmp matches ..64 positioned", "execute if score #ray zy.tmp < #rmax zy.tmp positioned")

IN_T, OUT_T, OPT_T, BIN_T = (0, 1, 3, 4, 6), (1, 3, 4, 5, 8), (1, 2, 3, 4, 5, 6, 7, 8), (5, 8)
OPTS = {1: ("p3", 2), 2: ("p12", 3), 4: ("p6", 3), 7: ("p15", 2)}        # options kept by the player
BOPT = (3, 5, 6, 8)                                                      # options kept by each bearer (Momentum mode, Perception mode, Transfusion stat)
W("link/aim.mcfunction", [
    "# every tick from core/tick. Emitter in the main hand = tuner (zy.tmode 1); V held = read-only view (zy.tmode 2).",
    "tag @e[tag=zy.lsel] remove zy.lsel",
    "scoreboard players set @s zy.lcard 0",
    "function zy:emitter/tier",
    "scoreboard players set @s zy.tmode 0",
    "execute if score @s zy.con matches 1 run scoreboard players set @s zy.tmode 2",
    "execute if score @s zy.mtier matches 1.. run scoreboard players set @s zy.tmode 1",
    "execute if score @s zy.tmode matches 0 run return run function zy:tune/push",
    "# reach in half-blocks: emitter Mk I-IV 12 / 16 / 20 / 24 blocks, view 32",
    "scoreboard players set #rmax zy.tmp 64",
    "execute if score @s zy.mtier matches 1 run scoreboard players set #rmax zy.tmp 24",
    "execute if score @s zy.mtier matches 2 run scoreboard players set #rmax zy.tmp 32",
    "execute if score @s zy.mtier matches 3 run scoreboard players set #rmax zy.tmp 40",
    "execute if score @s zy.mtier matches 4 run scoreboard players set #rmax zy.tmp 48",
    "scoreboard players set @s zy.lcard 2",
    "scoreboard players set #ray zy.tmp 0",
    "execute anchored eyes positioned ^ ^ ^0.6 run function zy:link/step",
    "execute unless entity @e[tag=zy.lsel,limit=1] run return run function zy:link/net",
    "scoreboard players set @s zy.lcard 1",
    "scoreboard players set #v1 zy.tmp 0", "scoreboard players set #v2 zy.tmp 0",
    "# a new bearer in sight starts on its first seal; zy.lpk = which of its seals is shown",
    "scoreboard players set #u zy.tmp -1",
    "execute store result score #u zy.tmp run scoreboard players get @e[tag=zy.lsel,limit=1] zy.uid",
    "execute unless score @s zy.lpu = #u zy.tmp run scoreboard players set @s zy.lpk 0",
    "scoreboard players operation @s zy.lpu = #u zy.tmp",
    "scoreboard players operation #pk zy.tmp = @s zy.lpk",
    "execute as @e[tag=zy.lsel,limit=1] run function zy:link/read",
    "scoreboard players operation @s zy.lpk = #pk zy.tmp",
    "scoreboard players operation @s zy.lsi = #li zy.tmp",
    "scoreboard players operation @s zy.lsn = #ln zy.tmp",
    "scoreboard players operation @s zy.lct = #lt zy.tmp",
    "scoreboard players operation @s zy.lmd = #lm zy.tmp",
    "execute as @e[tag=zy.lsel,limit=1] run function zy:link/ld",
    "scoreboard players operation @s zy.tin = @e[tag=zy.lsel,limit=1] zy.lin",
    "scoreboard players operation @s zy.tout = @e[tag=zy.lsel,limit=1] zy.lout",
    "scoreboard players set @s zy.tch 0"] +
    ["execute if score @s zy.lct matches %d run scoreboard players add @s zy.tch 1" % t for t in IN_T] +
    ["execute if score @s zy.lct matches %d run scoreboard players add @s zy.tch 2" % t for t in OUT_T] +
    ["execute if score @s zy.lct matches %d run scoreboard players add @s zy.tch 4" % t for t in OPT_T] +
    ["scoreboard players set @s zy.lop 0"] +
    [f"execute if score @s zy.lct matches {t} run scoreboard players operation @s zy.lop = @s zy.{p}" for t, (p, n) in OPTS.items()] +
    ["execute if score @s zy.lct matches 3 run scoreboard players operation @s zy.lop = @e[tag=zy.lsel,limit=1] zy.mm",
     "execute if score @s zy.lct matches 6 run scoreboard players operation @s zy.lop = @e[tag=zy.lsel,limit=1] zy.xs",
     "execute if score @s zy.lct matches 8 run scoreboard players set @s zy.lop 1"] +
    ["function zy:tune/fixsel", "function zy:link/digits",
     "execute if score #g4 zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,1.0,1.0],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 6 force @s",
     "function zy:tune/push"])
W("link/net.mcfunction", ["# nothing in sight: network card, only the overload interlock can be set",
                          "scoreboard players set @s zy.lct 9", "scoreboard players set @s zy.tch 4", "scoreboard players set @s zy.tsel 3",
                          "scoreboard players operation #v1 zy.tmp = @s zy.ntot", "scoreboard players set #v2 zy.tmp 0",
                          "scoreboard players operation @s zy.lop = @s zy.p16", "scoreboard players set @s zy.lsn 0", "function zy:link/digits", "function zy:tune/push"])

W("tune/bits.mcfunction", ["scoreboard players operation #b1 zy.tmp = @s zy.tch", "scoreboard players operation #b1 zy.tmp %= #2 zy.tmp",
                           "scoreboard players operation #b2 zy.tmp = @s zy.tch", "scoreboard players operation #b2 zy.tmp /= #2 zy.tmp",
                           "scoreboard players operation #b2 zy.tmp %= #2 zy.tmp",
                           "scoreboard players operation #b4 zy.tmp = @s zy.tch", "scoreboard players operation #b4 zy.tmp /= #k4 zy.tmp"])
fix = ["# keep the selected gauge on one this seal has (1 IN, 2 OUT, 3 OPTION)",
       "function zy:tune/bits",
       "execute unless score @s zy.tsel matches 1..3 run scoreboard players set @s zy.tsel 1"]
for _ in range(2):
    fix += ["execute if score @s zy.tsel matches 1 if score #b1 zy.tmp matches 0 run scoreboard players set @s zy.tsel 2",
            "execute if score @s zy.tsel matches 2 if score #b2 zy.tmp matches 0 run scoreboard players set @s zy.tsel 3",
            "execute if score @s zy.tsel matches 3 if score #b4 zy.tmp matches 0 run scoreboard players set @s zy.tsel 1"]
W("tune/fixsel.mcfunction", fix)
W("tune/click.mcfunction", [
    "# right-click with the emitter in the main hand (after link/aim this tick): next gauge; after the last gauge of a seal,",
    "# the next seal of the same bearer (IN > OUT > OPTION > next seal...)",
    "execute unless score @s zy.lcard matches 1.. run return 0",
    "function zy:tune/bits",
    "scoreboard players set #last zy.tmp 1",
    "execute if score #b2 zy.tmp matches 1 run scoreboard players set #last zy.tmp 2",
    "execute if score #b4 zy.tmp matches 1 run scoreboard players set #last zy.tmp 3",
    "execute if score @s zy.tsel >= #last zy.tmp if score @s zy.lsn matches 2.. run return run function zy:tune/next_seal",
    "scoreboard players add @s zy.tsel 1",
    "execute if score @s zy.tsel > #last zy.tmp run scoreboard players set @s zy.tsel 1",
    "function zy:tune/fixsel",
    "playsound zy:ui.tick player @s ~ ~ ~ 0.6 1.25",
    "function zy:tune/push"])
W("tune/next_seal.mcfunction", [
    "# the bearer in sight carries several seals: show the next one, on its first gauge",
    "scoreboard players add @s zy.lpk 1",
    "scoreboard players set @s zy.tsel 1",
    "playsound zy:ui.tick player @s ~ ~ ~ 0.7 0.9",
    "playsound zy:ui.blip player @s ~ ~ ~ 0.4 1.6",
    "execute if entity @s[tag=zy.cur] run return run function zy:link/aim",
    "tag @s add zy.cur", "function zy:link/aim", "tag @s remove zy.cur"])
W("tune/reset.mcfunction", [
    "execute as @e[tag=zy.lsel,limit=1] run scoreboard players set @s zy.lin 4",
    "execute as @e[tag=zy.lsel,limit=1] run scoreboard players set @s zy.lout 4",
    "execute at @e[tag=zy.lsel,limit=1] run particle minecraft:electric_spark ~ ~0.8 ~ 0.4 0.5 0.4 0.15 18 force",
    "playsound zy:console.open player @s ~ ~ ~ 0.6 1.5",
    "execute as @e[tag=zy.lsel,limit=1] run function zy:link/sv",
    "scoreboard players set @s zy.tin 4", "scoreboard players set @s zy.tout 4", "function zy:tune/push"])
for nm, d in (("up", 1), ("down", -1)):
    W(f"tune/{nm}.mcfunction", [
        f"# wheel {nm} with the emitter in the main hand", f"scoreboard players set #dir zy.tmp {d}",
        "execute unless score @s zy.tmode matches 1 run return 0",
        "tag @s add zy.cur",
        "scoreboard players operation #lt zy.tmp = @s zy.lct",
        "execute if score @s zy.lcard matches 1 as @e[tag=zy.lsel,limit=1] run function zy:link/ld",
        "execute if score @s zy.lcard matches 2 run function zy:link/opt/p16",
        "execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 3 run function zy:tune/opt",
        "execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 1 as @e[tag=zy.lsel,limit=1] at @s run function zy:tune/in",
        "execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 2 as @e[tag=zy.lsel,limit=1] at @s run function zy:tune/out",
        "execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 1..2 as @e[tag=zy.lsel,limit=1] run function zy:link/sv",
        "execute if score @s zy.lcard matches 1 run function zy:link/aim",
        "tag @s remove zy.cur",
        "function zy:tune/push"])
pitch = ["0.7", "0.85", "1.0", "1.2", "1.45"]
for f in ("tune/stat", "tune/essw", "tune/ew1", "tune/ew2", "tune/ew3", "tune/ew4"):
    if os.path.exists(os.path.join(F, f + ".mcfunction")): os.remove(os.path.join(F, f + ".mcfunction"))
for ch, sc_, part in (("in", "lin", "minecraft:reverse_portal ~ ~1 ~ 0.3 0.5 0.3 0.6"), ("out", "lout", "minecraft:end_rod ~ ~1 ~ 0.2 0.4 0.2 0.06")):
    ln = [f"# as the bearer in sight: {sc_.upper()} +/- one notch (25 %)", f"scoreboard players operation #old zy.tmp = @s zy.{sc_}"]
    if ch == "out":
        ln += [f"execute if score {CUR} zy.lct matches 5 run function zy:tune/binary",
               f"execute if score {CUR} zy.lct matches 8 run function zy:tune/binary",
               f"execute unless score {CUR} zy.lct matches 5 unless score {CUR} zy.lct matches 8 run scoreboard players operation @s zy.lout += #dir zy.tmp"]
    else:
        ln += [f"scoreboard players operation @s zy.{sc_} += #dir zy.tmp"]
    ln += [f"execute if score @s zy.{sc_} matches ..-1 run scoreboard players set @s zy.{sc_} 0",
           f"execute if score @s zy.{sc_} matches 5.. run scoreboard players set @s zy.{sc_} 4",
           f"execute if score @s zy.{sc_} = #old zy.tmp run return run playsound zy:seal.resist player {CUR} ~ ~ ~ 0.35 1.8"]
    ln += [f"execute if score @s zy.{sc_} matches {i} run playsound zy:ui.tick player {CUR} ~ ~ ~ 0.7 {p}" for i, p in enumerate(pitch)]
    ln += [f"execute if score @s zy.{sc_} > #old zy.tmp run particle {part} 14 force",
           f"execute if score @s zy.{sc_} < #old zy.tmp run particle minecraft:smoke ~ ~1 ~ 0.25 0.4 0.25 0.01 6 force"]
    W(f"tune/{ch}.mcfunction", ln)
W("tune/binary.mcfunction", ["# ON / OFF channel (Perception)",
                             "execute if score #dir zy.tmp matches 1 run scoreboard players set @s zy.lout 4",
                             "execute if score #dir zy.tmp matches -1 run scoreboard players set @s zy.lout 0"])
W("tune/opt.mcfunction", ["# option of the seal in sight, forward (wheel up) or back (wheel down)"] +
  [f"execute if score @s zy.lct matches {t} as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t{t}" for t in BOPT] +
  ["execute if score #dir zy.tmp matches 1 run return run function zy:link/opt"] +
  [f"execute if score @s zy.lct matches {t} run return run function zy:link/optb/{p}" for t, (p, n) in OPTS.items()])
for t, (p, n) in OPTS.items():
    W(f"link/optb/{p}.mcfunction", [f"scoreboard players remove @s zy.{p} 1", f"execute if score @s zy.{p} matches ..-1 run scoreboard players set @s zy.{p} {n - 1}",
                                    "playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5"])
W("tune/push.mcfunction", [
    "# HUD resource zy:hud/tune_v = mode*1e6 + gauge*1e5 + type*1e4 + IN*10 + OUT (5 = no such channel); sent on change",
    "scoreboard players set #tq zy.tmp 0",
    "execute if score @s zy.lcard matches 1.. run function zy:tune/pack",
    "execute unless score @s zy.qtune = #tq zy.tmp run apoli:resource operation @s zy:hud/tune_v = #tq zy.tmp",
    "scoreboard players operation @s zy.qtune = #tq zy.tmp"])
W("tune/pack.mcfunction", [
    "function zy:tune/bits",
    "scoreboard players operation #tq zy.tmp = @s zy.tmode", "scoreboard players operation #tq zy.tmp *= #10 zy.tmp",
    "scoreboard players operation #tq zy.tmp += @s zy.tsel", "scoreboard players operation #tq zy.tmp *= #10 zy.tmp",
    "scoreboard players operation #tq zy.tmp += @s zy.lct", "scoreboard players operation #tq zy.tmp *= #100 zy.tmp", "scoreboard players operation #tq zy.tmp *= #10 zy.tmp",  # type sits at 1e4
    "scoreboard players set #tl zy.tmp 5", "execute if score #b1 zy.tmp matches 1 run scoreboard players operation #tl zy.tmp = @s zy.tin",
    "scoreboard players set #tr zy.tmp 5", "execute if score #b2 zy.tmp matches 1 run scoreboard players operation #tr zy.tmp = @s zy.tout",
    "scoreboard players operation #tq zy.tmp += #tl zy.tmp", "scoreboard players operation #tq zy.tmp *= #10 zy.tmp",
    "scoreboard players operation #tq zy.tmp += #tr zy.tmp"])

# ------------------------------------------------------------------ V: read-only, the wheel and primary key are free again
for f in ("con_up", "con_down", "con_tab", "con_opt"):
    p = os.path.join(P, "input", f + ".json")
    if os.path.exists(p): os.remove(p)
for f in ("rcon/next", "rcon/prev", "rcon/cycle", "link/mode_next", "link/mode_prev", "link/mode"):
    p = os.path.join(F, f + ".mcfunction")
    if os.path.exists(p): os.remove(p)
if os.path.isdir(os.path.join(F, "link", "mode")): shutil.rmtree(os.path.join(F, "link", "mode"))
def wheel(d):
    return {"type": "apoli:action_on_scroll_wheel", "direction": d, "scroll_amount": 1, "prevent_hotbar_change": True, "cooldown": 2,
            "condition": {"type": "apoli:and", "conditions": [
                {"type": "apoli:resource", "resource": "zy:hud/tune_v", "comparison": ">=", "compare_to": 1000000},
                {"type": "apoli:resource", "resource": "zy:hud/tune_v", "comparison": "<", "compare_to": 2000000},
                {"type": "apoli:sneaking"},
                {"type": "apoli:equipped_item", "equipment_slot": "mainhand",
                 "item_condition": {"type": "apoli:ingredient", "ingredient": {"item": "minecraft:warped_fungus_on_a_stick"}}}]},
            "hud_render": {"should_render": False},
            "entity_action": {"type": "apoli:execute_command", "command": "function zy:tune/" + ("up" if d == "up" else "down")}, "hidden": True}
jd(os.path.join(P, "input", "tune_up.json"), wheel("up")); jd(os.path.join(P, "input", "tune_down.json"), wheel("down"))
op = os.path.join(D, "origins", "zyon.json"); o = jl(op)
o["powers"] = [x for x in o["powers"] if x not in ("zy:input/con_up", "zy:input/con_down", "zy:input/con_tab", "zy:input/con_opt")]
for x in ("zy:input/tune_up", "zy:input/tune_down", "zy:hud/tune"):
    if x not in o["powers"]: o["powers"].append(x)
jd(op, o)

# ================================================================== HUD: gauges beside the crosshair
TEX = os.path.join(R, "textures", "gui", "hud", "tune"); os.makedirs(TEX, exist_ok=True)
GW_, GH_ = 17, 54
def chevron(d, x, y, up, a):
    # 11 x 6 chevron, 2 px thick, apex up or down
    for i in range(6):
        yy = y + (5 - i if up else i)
        for xx in (x + i, x + i + 1, x + 10 - i, x + 9 - i):
            if x <= xx <= x + 10: d.point((xx, yy), fill=(255, 255, 255, a))
def gauge(up):
    im = Image.new("RGBA", (GW_, GH_ * 6)); d = ImageDraw.Draw(im)
    for lvl in range(6):
        oy = lvl * GH_
        d.rectangle([1, oy + 1, GW_ - 2, oy + GH_ - 2], fill=(0, 0, 0, 95))           # dark backing: readable on sky and snow
        d.rectangle([2, oy, GW_ - 3, oy], fill=(0, 0, 0, 95)); d.rectangle([2, oy + GH_ - 1, GW_ - 3, oy + GH_ - 1], fill=(0, 0, 0, 95))
        rail = 1 if not up else GW_ - 2
        d.line([(rail, oy + 2), (rail, oy + GH_ - 3)], fill=(255, 255, 255, 200 if lvl < 5 else 90))
        if lvl == 5:
            for k in range(-3, 4): d.point((GW_ // 2 + k, oy + GH_ // 2), fill=(255, 255, 255, 150))
            continue
        for i in range(4):                       # i = 0 bottom cell, filled from the bottom
            chevron(d, 3, oy + GH_ - 5 - 6 - i * 12, up, 255 if i < lvl else 55)
    im.save(os.path.join(TEX, "gauge_up.png" if up else "gauge_down.png"))
gauge(False); gauge(True)
sel = Image.new("RGBA", (GW_ + 6, GH_ + 6)); d = ImageDraw.Draw(sel)
w_, h_ = sel.size
for (x0, y0, dx, dy) in ((0, 0, 1, 1), (w_ - 1, 0, -1, 1), (0, h_ - 1, 1, -1), (w_ - 1, h_ - 1, -1, -1)):
    for k in range(5):
        for th in (0, 1): d.point((x0 + dx * k, y0 + dy * th), fill=(255, 255, 255, 255)); d.point((x0 + dx * th, y0 + dy * k), fill=(255, 255, 255, 255))
sel.save(os.path.join(TEX, "select.png"))

COLS = [(0.65, 0.41, 0.94), (0.94, 0.25, 0.28), (1.0, 0.59, 0.16), (0.25, 0.61, 1.0), (0.38, 0.86, 0.38), (0.86, 0.89, 1.0),
        (1.0, 0.78, 0.22), (0.91, 0.31, 0.91), (0.25, 0.91, 0.91), (0.35, 0.9, 1.0)]
RV = "resource(zy:hud/tune_v)"
MODE = f"floor({RV} / 1000000)"; SEL = f"(floor({RV} / 100000) - 10 * floor({RV} / 1000000))"
TYP = f"(floor({RV} / 10000) - 10 * floor({RV} / 100000))"; LV = f"(floor({RV} / 10) - 10 * floor({RV} / 100))"; RVv = f"({RV} - 10 * floor({RV} / 10))"
def col(i): return " + ".join(f"{c[i]} * max(0, 1 - abs({TYP} - {k}))" for k, c in enumerate(COLS))
def is_(e, v): return f"max(0, 1 - abs({e} - {v}))"
ON = {"type": "apoli:resource", "resource": "zy:hud/tune_v", "comparison": ">=", "compare_to": 1}
def ov(tex, x, v, alpha, w=GW_, h=GH_, th=GH_ * 6):
    return {"texture": f"zy:textures/gui/hud/tune/{tex}.png", "draw_mode": "texture", "draw_phase": "below_hud", "hide_with_hud": True,
            "visible_in_third_person": False, "anchor": "center", "x": x, "y": 0, "width": w, "height": h, "u": 0, "v": v,
            "region_width": w, "region_height": h, "texture_width": w, "texture_height": th, "strength": alpha, "condition": ON,
            "red": col(0), "green": col(1), "blue": col(2)}
GX = 62
RSEL = is_(SEL, 2)                                              # right gauge: OUT
pulse = "(0.7 + 0.3 * sin(world_time * 0.35))"
tune_power = {"type": "apoli:multiple", "hidden": True,
              "v": {"type": "apoli:resource", "min": 0, "max": 9999999, "start_value": 0, "hud_render": {"should_render": False}},
              "draw": {"type": "apoli:overlay", "overlays": [
                  ov("gauge_down", -GX, f"{LV} * {GH_}", f"(0.6 + 0.4 * {is_(SEL, 1)}) * (1 - {is_(TYP, 9)})"),
                  ov("gauge_up", GX, f"{RVv} * {GH_}", f"(0.6 + 0.4 * {RSEL}) * (1 - {is_(TYP, 9)})"),
                  ov("select", -GX, 0, f"{is_(SEL, 1)} * {is_(MODE, 1)} * {pulse}", GW_ + 6, GH_ + 6, GH_ + 6),
                  ov("select", GX, 0, f"{RSEL} * {is_(MODE, 1)} * {pulse}", GW_ + 6, GH_ + 6, GH_ + 6)]}}
jd(os.path.join(P, "hud", "tune.json"), tune_power)

# ------------------------------------------------------------------ half-height font for the subtitle bar (Apoli draws it x2)
term = Image.open(os.path.join(R, "textures", "font", "term.png")).convert("RGBA")
tj = jl(os.path.join(R, "font", "term.json")); rows = tj["providers"][1]["chars"]
sheet = Image.new("RGBA", (128, 8 * (len(rows) + 1)))
for r in range(len(rows)): sheet.alpha_composite(term.crop((0, r * 9, 128, r * 9 + 8)), (0, r * 8))
ex = ImageDraw.Draw(sheet); y0 = len(rows) * 8
for i in range(4): ex.line([(2 - i + 2, y0 + 2 + i), (2 + i + 2, y0 + 2 + i)], fill=(255, 255, 255, 255))      # ▲ in cell 0
for i in range(4): ex.line([(8 + 2 - i + 2, y0 + 5 - i), (8 + 2 + i + 2, y0 + 5 - i)], fill=(255, 255, 255, 255))  # ▼ in cell 1
sheet.save(os.path.join(R, "textures", "font", "tune.png"))
ASC = -16          # glyph top = 2 x (5 + 7 - ascent) = 56 GUI px under the crosshair, just below the timer ring
prov = [{"type": "space", "advances": {" ": 2}},
        {"type": "bitmap", "file": "zy:font/tune.png", "height": 4, "ascent": ASC, "chars": rows + ["▲▼" + "\u0000" * 14]}]
for i, nm in enumerate(("siphon", "life", "relay", "momentum", "alteration", "erase", "essence", "anchor", "reveal")):
    prov.append({"type": "bitmap", "file": f"zy:font/hud/{nm}.png", "height": 4, "ascent": ASC, "chars": [chr(0xE000 + i)]})
jd(os.path.join(R, "font", "tune.json"), {"providers": prov})

# ------------------------------------------------------------------ texts: one line under the ring + hint in the action bar
def sc(o, v, cmp="=="): return {"type": "apoli:scoreboard", "objective": o, "comparison": cmp, "compare_to": v}
def AND(*c): return {"type": "apoli:and", "conditions": list(c)}
def OR(*c): return {"type": "apoli:or", "conditions": list(c)}
TUNE, TERM = "zy:tune", "zy:term"; GREY, WHITE, DIM = "#9aa4b8", "#e6f7ff", "#6f7a8e"
SEAL = {0: "#a569f0", 1: "#f04048", 2: "#ff9628", 3: "#409cff", 4: "#60dc60", 5: "#dce4ff", 6: "#ffc838", 7: "#e850e8", 8: "#40e8e8"}
def t(k, col=GREY, font=TUNE): return {"translate": k, "fallback": EN[k], "font": font, "color": col}
def lit(s_, col=WHITE): return {"text": s_, "font": TUNE, "color": col}
C1 = sc("zy.lcard", 1)
def digits(base, p, fmt, col=WHITE):
    out = []
    for x in range(1, 10): out.append({"text": lit(str(x), col), "condition": AND(*base, sc(f"zy.{p}2", x))})
    for x in range(10):
        extra = [] if (fmt == "t" or x > 0) else [sc(f"zy.{p}2", 1, ">=")]
        out.append({"text": lit(str(x), col), "condition": AND(*base, sc(f"zy.{p}1", x), *extra)})
    if fmt == "t": out.append({"text": lit(".", col), "condition": AND(*base)})
    for x in range(10): out.append({"text": lit(str(x), col), "condition": AND(*base, sc(f"zy.{p}0", x))})
    return out
L("zy.tune.in", "IN ", "ENTRÉE "); L("zy.tune.out", "OUT ", "SORTIE "); L("zy.tune.opt", "OPTION  ", "OPTION  ")
L("zy.tune.on", "ON", "ACTIF"); L("zy.tune.off", "OFF", "COUPÉ")
L("zy.tune.flux_s", " FLUX/S", " FLUX/S")
L("zy.tune.life.in", "SHARES ", "PARTAGE "); L("zy.tune.life.in2", " % OF ITS WOUNDS", " % DE SES BLESSURES")
L("zy.tune.life.out", "TAKES ", "ENCAISSE "); L("zy.tune.life.out2", " % OF THE SHARE", " % DU PARTAGE")
L("zy.tune.you.0", "YOU: LINKED", "TOI : LIÉ"); L("zy.tune.you.1", "YOU: ISOLATED", "TOI : ISOLÉ")
L("zy.tune.range", "RANGE ", "PORTÉE "); L("zy.tune.m", " M", " M")
for i, v in enumerate(("  (50 %)", "  (75 %)", "  (100 %)")): L(f"zy.tune.rr.{i}", v, v)
L("zy.tune.mom.0", "PULLED BEYOND 4 M", "ATTIRÉ AU-DELÀ DE 4 M"); L("zy.tune.mom.1", "PUSHED UNDER 7 M", "REPOUSSÉ SOUS 7 M")
L("zy.tune.mom.2", "HELD BETWEEN 3 AND 6 M", "TENU ENTRE 3 ET 6 M"); L("zy.tune.mom.pull", " · STRENGTH ", " · FORCE ")
L("zy.tune.free", "LEFT ALONE", "LAISSÉ LIBRE")
L("zy.tune.momo.0", "PULL", "ATTIRER"); L("zy.tune.momo.1", "PUSH", "REPOUSSER"); L("zy.tune.momo.2", "LEASH", "LAISSE")
L("zy.tune.mom.in", "TAKES ", "PREND "); L("zy.tune.mom.in2", " % OF ITS SPEED", " % DE SA VITESSE")
L("zy.tune.siph.fat", "  · TIRED ", "  · FATIGUE "); L("zy.tune.pct", " %", " %")
L("zy.tune.tx.take", "TAKES ", "PREND "); L("zy.tune.tx.give", "RECEIVES ", "REÇOIT ")
L("zy.tune.tx.u0", " ARMOR", " ARMURE"); L("zy.tune.tx.u1", " ATTACK", " ATTAQUE"); L("zy.tune.tx.u2", " MAX HEALTH", " PV MAX")
L("zy.tune.tx.o0", "STAT: ARMOR", "STAT : ARMURE"); L("zy.tune.tx.o1", "STAT: ATTACK", "STAT : ATTAQUE"); L("zy.tune.tx.o2", "STAT: MAX HEALTH", "STAT : PV MAX")
L("zy.tune.per.0", "MODE: ERASE", "MODE : EFFACER"); L("zy.tune.per.1", "MODE: REVEAL", "MODE : RÉVÉLER")
L("zy.tune.alt.in", "SENDS ITS EFFECTS · ", "DONNE SES EFFETS · "); L("zy.tune.alt.in2", " % OF THEIR TIME", " % DE LEUR DURÉE")
L("zy.tune.alt.out", "GETS ", "REÇOIT "); L("zy.tune.alt.out2", " % OF THE TIME", " % DE LA DURÉE")
L("zy.tune.alt.0", "SHARES: HARMFUL", "PARTAGE : NÉFASTES"); L("zy.tune.alt.1", "SHARES: BENEFICIAL", "PARTAGE : BÉNÉFIQUES"); L("zy.tune.alt.2", "SHARES: ALL", "PARTAGE : TOUS")
L("zy.tune.erase.on", "ERASED · ", "EFFACÉ · "); L("zy.tune.erase.off", "VISIBLE · FREE", "VISIBLE · GRATUIT")
L("zy.tune.anc.0", "ON SHATTER: RECALL", "À LA RUPTURE : RAPPEL"); L("zy.tune.anc.1", "ON SHATTER: SWAP", "À LA RUPTURE : ÉCHANGE")
L("zy.tune.rev.on", "GLOWS · NO INVISIBILITY", "BRILLE · PLUS D'INVISIBILITÉ"); L("zy.tune.rev.off", "NOT REVEALED", "NON RÉVÉLÉ")
L("zy.tune.net", "NETWORK  ", "RÉSEAU  "); L("zy.tune.nodes", " NODES · OVERLOAD ", " NŒUDS · SURCHARGE ")
L("zy.tune.ov.0", "ALLOWED · A 4TH SEAL EXPLODES", "AUTORISÉE · UN 4E SCEAU EXPLOSE"); L("zy.tune.ov.1", "BLOCKED · 3 SEALS MAX", "BLOQUÉE · 3 SCEAUX MAX")
L("zy.tune.hint.edit", "SNEAK+WHEEL · DOSE    RIGHT-CLICK · NEXT", "ACCROUPI+MOLETTE · DOSER    CLIC DROIT · SUIVANT")
L("zy.tune.hint.opt", "SNEAK+WHEEL · CHANGE    RIGHT-CLICK · NEXT", "ACCROUPI+MOLETTE · CHANGER    CLIC DROIT · SUIVANT")
L("zy.tune.hint.net", "SNEAK+WHEEL · OVERLOAD    AIM AT A BEARER TO TUNE IT", "ACCROUPI+MOLETTE · SURCHARGE    VISE UN PORTEUR")
L("zy.tune.hint.view", "READ ONLY · EMITTER IN MAIN HAND TO TUNE", "LECTURE SEULE · ÉMETTEUR EN MAIN POUR RÉGLER")
PCT = ["0 %", "25 %", "50 %", "75 %", "100 %"]
line_ = []
def E(text, *cond): line_.append({"text": text, "condition": AND(*cond)})
for k, c in SEAL.items():
    E({"text": chr(0xE000 + k) + " ", "font": TUNE, "color": c}, C1, sc("zy.lct", k))
E({"text": "◆ ", "font": TUNE, "color": "#5ae6ff"}, sc("zy.lcard", 2))
for n in range(2, 5):                                   # several seals on this bearer: which one is shown
    for i in range(1, n + 1): E(lit(f"{i}/{n}  ", DIM), C1, sc("zy.lsn", n), sc("zy.lsi", i))
S1, S2, S3 = sc("zy.tsel", 1), sc("zy.tsel", 2), sc("zy.tsel", 3)
for k, c in SEAL.items():
    E(t("zy.tune.in", c), C1, sc("zy.lct", k), S1); E(t("zy.tune.out", c), C1, sc("zy.lct", k), S2); E(t("zy.tune.opt", c), C1, sc("zy.lct", k), S3)
for i, p in enumerate(PCT):
    E(lit("▼ " + p + "   ", WHITE), C1, S1, sc("zy.tin", i))
    E(lit("▲ " + p + "   ", WHITE), C1, S2, sc("zy.tout", i), *[{"type": "apoli:scoreboard", "objective": "zy.lct", "comparison": "!=", "compare_to": b} for b in BIN_T])
binq = OR(*[sc("zy.lct", b) for b in BIN_T])
line_.append({"text": {"text": "", "extra": [lit("▲ ", WHITE), t("zy.tune.on", "#60dc60"), lit("   ")]}, "condition": AND(C1, S2, binq, sc("zy.tout", 1, ">="))})
line_.append({"text": {"text": "", "extra": [lit("▲ ", WHITE), t("zy.tune.off", "#ff5a5a"), lit("   ")]}, "condition": AND(C1, S2, binq, sc("zy.tout", 0))})
B = lambda k, s_: [C1, sc("zy.lct", k), s_]
# Siphon: Flux per second (fatigue included) and the source's fatigue
E(lit("+", WHITE), *B(0, S1)); line_ += digits(B(0, S1), "la", "t"); E(t("zy.tune.flux_s"), *B(0, S1))
E(t("zy.tune.siph.fat"), *B(0, S1)); line_ += digits(B(0, S1), "lb", "i"); E(t("zy.tune.pct"), *B(0, S1))
# Life
E(t("zy.tune.life.in"), *B(1, S1)); line_ += digits(B(1, S1), "la", "i"); E(t("zy.tune.life.in2"), *B(1, S1))
E(t("zy.tune.life.out"), *B(1, S2)); line_ += digits(B(1, S2), "lb", "i"); E(t("zy.tune.life.out2"), *B(1, S2))
for i in range(2): E(t(f"zy.tune.you.{i}", WHITE), *B(1, S3), sc("zy.lop", i))
# Relay
E(t("zy.tune.range"), *B(2, S3)); line_ += digits(B(2, S3), "la", "i"); E(t("zy.tune.m"), *B(2, S3))
for i in range(3): E(t(f"zy.tune.rr.{i}"), *B(2, S3), sc("zy.lop", i))
# Momentum: IN = speed taken, OUT = pull strength, OPTION = pull / push / leash (per bearer)
E(t("zy.tune.mom.in"), *B(3, S1)); line_ += digits(B(3, S1), "la", "i"); E(t("zy.tune.mom.in2"), *B(3, S1))
for i in range(3): E(t(f"zy.tune.mom.{i}"), *B(3, S2), sc("zy.lop", i), sc("zy.tout", 1, ">="))
E(t("zy.tune.free"), *B(3, S2), sc("zy.tout", 0))
for i in range(3): E(t(f"zy.tune.momo.{i}", WHITE), *B(3, S3), sc("zy.lop", i))
# Alteration
E(t("zy.tune.alt.in"), *B(4, S1)); line_ += digits(B(4, S1), "la", "i"); E(t("zy.tune.alt.in2"), *B(4, S1))
E(t("zy.tune.alt.out"), *B(4, S2)); line_ += digits(B(4, S2), "lb", "i"); E(t("zy.tune.alt.out2"), *B(4, S2))
for i in range(3): E(t(f"zy.tune.alt.{i}", WHITE), *B(4, S3), sc("zy.lop", i))
# Perception (5 = erase mode, 8 = reveal mode): OUT on / off, OPTION = mode
E(t("zy.tune.erase.on"), *B(5, S2), sc("zy.tout", 1, ">=")); line_ += digits(B(5, S2) + [sc("zy.tout", 1, ">=")], "la", "t")
E(t("zy.tune.flux_s"), *B(5, S2), sc("zy.tout", 1, ">=")); E(t("zy.tune.erase.off"), *B(5, S2), sc("zy.tout", 0))
E(t("zy.tune.rev.on"), *B(8, S2), sc("zy.tout", 1, ">=")); E(t("zy.tune.rev.off"), *B(8, S2), sc("zy.tout", 0))
for k in (5, 8):
    for i in range(2): E(t(f"zy.tune.per.{i}", WHITE), *B(k, S3), sc("zy.lop", i))
# Transfusion (6): IN = dose, OPTION = stat; the line shows what really flows (zy.lmd 0 = you take, 1 = it receives from you)
for m, key in ((0, "zy.tune.tx.take"), (1, "zy.tune.tx.give")):
    E(t(key), *B(6, S1), sc("zy.lmd", m))
line_ += digits(B(6, S1), "la", "t")
for i in range(3): E(t(f"zy.tune.tx.u{i}"), *B(6, S1), sc("zy.lop", i))
for i in range(3): E(t(f"zy.tune.tx.o{i}", WHITE), *B(6, S3), sc("zy.lop", i))
# Anchor
for i in range(2): E(t(f"zy.tune.anc.{i}", WHITE), *B(7, S3), sc("zy.lop", i))
# Network
N2 = [sc("zy.lcard", 2)]
E(t("zy.tune.net", "#5ae6ff"), *N2); line_ += digits(N2, "la", "i"); E(t("zy.tune.nodes"), *N2)
E(t("zy.tune.ov.0", "#ff5a5a"), *N2, sc("zy.lop", 0)); E(t("zy.tune.ov.1", "#60dc60"), *N2, sc("zy.lop", 1))
M1, M2 = sc("zy.tmode", 1), sc("zy.tmode", 2)
hints = [{"text": t("zy.tune.hint.edit", DIM, TERM), "condition": AND(M1, C1, OR(S1, S2))},
         {"text": t("zy.tune.hint.opt", DIM, TERM), "condition": AND(M1, C1, S3)},
         {"text": t("zy.tune.hint.net", DIM, TERM), "condition": AND(M1, *N2)},
         {"text": t("zy.tune.hint.view", DIM, TERM), "condition": AND(M2, sc("zy.lcard", 1, ">="))}]
tp = os.path.join(P, "hud", "text.json"); tj_ = jl(tp); acts = tj_["entity_action"]["actions"]
def bar(n):
    b = [a for a in acts if a.get("bar") == n]
    if b: return b[0]
    acts.append({"type": "apoli:text", "bar": n, "text": []}); return acts[-1]
def is_link(e):
    s_ = json.dumps(e); return '"zy.lcard"' in s_ or "zy.card." in s_ or "zy.tune." in s_ or "zy.link." in s_
sb = bar("subtitle"); sb["text"] = [e for e in sb["text"] if not is_link(e)] + line_
ab = bar("actionbar"); ab["text"] = [e for e in ab["text"] if not is_link(e)] + hints
jd(tp, tj_)

# ================================================================== debug: give the gear
def rres(n): return jl(os.path.join(D, "recipe", f"emitter_{n}.json"))["result"]
def comp_snbt(c):
    parts = []
    for k, v in c.items():
        k2 = k.replace("minecraft:", "")
        if k2 in ("item_name",): parts.append(f"{k2}='{v}'")
        elif k2 == "lore": parts.append("lore=[" + ",".join(f"'{x}'" for x in v) + "]")
        elif k2 == "custom_data": parts.append(f"custom_data={v}")
        elif isinstance(v, bool): parts.append(f"{k2}={'true' if v else 'false'}")
        elif isinstance(v, str): parts.append(f'{k2}="{v}"')
        else: parts.append(f"{k2}={v}")
    return ",".join(parts)
gear = ["# /function zy:debug/gear: the four Link Emitters + 16 Sigilite shards"]
for n in range(1, 5):
    r_ = rres(n); c_ = dict(r_["components"]); c_["minecraft:custom_data"] = {"zy": {"emitter": 1}}   # smithing results carry no marker
    gear.append(f"give @s {r_['id']}[{comp_snbt(c_)}] 1")
shard = ('give @s minecraft:debug_stick[custom_model_data=7300,max_stack_size=64,enchantment_glint_override=false,rarity="uncommon",'
         'item_name=\'{"translate": "zy.item.sigilite", "fallback": "Sigilite Shard"}\','
         'lore=[\'{"translate": "zy.item.sigilite.l1", "fallback": "A splinter of crystallised network memory.", "color": "gray", "italic": false}\','
         '\'{"translate": "zy.item.sigilite.l2", "fallback": "Only a ZyoN feels it inside deepslate ores.", "color": "dark_purple", "italic": false}\'],'
         'custom_data={zy:{shard:1}}] 16')
gear += [shard, "playsound zy:emitter.fire player @s ~ ~ ~ 0.6 1.4",
         'tellraw @s {"translate":"zy.dbg.gear","fallback":"Gear given: Link Emitter Mk I-IV + 16 Sigilite. Off-hand = launcher, main hand = tuner.","color":"aqua"}']
W("debug/gear.mcfunction", gear)
L("zy.dbg.gear", "Gear given: Link Emitter Mk I-IV + 16 Sigilite. Off-hand = launcher, main hand = tuner.",
  "Équipement donné : Émetteur de liaison Mk I-IV + 16 Sigilite. Main secondaire = lanceur, main principale = réglage.")
L("zy.dbg.btn.gear", "[GEAR]", "[ÉQUIPEMENT]"); L("zy.dbg.hover.gear", "Link Emitter Mk I-IV + 16 Sigilite shards", "Émetteur de liaison Mk I-IV + 16 éclats de Sigilite")
hp = rd("debug/help.mcfunction").rstrip("\n").split("\n")
hp = [l for l in hp if "zy:debug/gear" not in l]
hp.append('tellraw @s ["  ", {"translate": "zy.dbg.btn.gear", "fallback": "[GEAR]", "color": "aqua", "bold": true, "clickEvent": {"action": "run_command", "value": "/function zy:debug/gear"}, '
          '"hoverEvent": {"action": "show_text", "contents": {"translate": "zy.dbg.hover.gear", "fallback": "Link Emitter Mk I-IV + 16 Sigilite shards", "color": "gray"}}}]')
W("debug/help.mcfunction", hp)

# ================================================================== descriptions
L("zy.power.console.name", "§bLink View", "§bVue de liaison")
L("zy.power.console.desc", "§7Hold V: read your link with the bearer in sight. To §bchange§7 it, hold the §bLink Emitter§7 in your main hand.",
  "§7Maintiens V : lis ton lien avec le porteur visé. Pour le §bmodifier§7, prends l'§bÉmetteur de liaison§7 en main principale.")
L("zy.badge.console.key", "§b§lCONTROLS\n§f3rd key (V), tap §8→ §7Siphon ⇄ last seal\n§f3rd key (V), hold §8→ §7read-only view of the bearer in sight\n§fLink Emitter in the main hand §8→ §7tuner (see the Emitter)",
  "§b§lCOMMANDES\n§f3e touche (V), appui §8→ §7Siphon ⇄ dernier sceau\n§f3e touche (V), maintien §8→ §7lecture du lien du porteur visé\n§fÉmetteur en main principale §8→ §7réglage (voir l'Émetteur)")
L("zy.badge.console.params", "§d§lOPTIONS §8(emitter, OPTION gauge)\n§f§5Siphon §8→ §7stop at Flux 10 / 14 / 18 / 20\n§f§cLife §8→ §7you linked / isolated\n§f§6Relay §8→ §7range 50 / 75 / 100 %\n§f§9Momentum §8→ §7pull (beyond 4 m) / push (under 7 m)\n§f§aAlteration §8→ §7harmful (+ fire) / beneficial / all\n§f§dAnchor §8→ §7recall / swap\n§fNetwork §8→ §7overload allowed (a 4th seal on one being makes it explode after 2 s) / blocked (3 seals max)",
  "§d§lOPTIONS §8(émetteur, jauge OPTION)\n§f§5Siphon §8→ §7arrêt à Flux 10 / 14 / 18 / 20\n§f§cVie §8→ §7toi lié / isolé\n§f§6Relais §8→ §7portée 50 / 75 / 100 %\n§f§9Élan §8→ §7attirer (au-delà de 4 m) / repousser (sous 7 m)\n§f§aAltération §8→ §7néfastes (+ feu) / bénéfiques / tous\n§f§dAncre §8→ §7rappel / échange\n§fRéseau §8→ §7surcharge autorisée (un 4e sceau sur un même être le fait exploser au bout de 2 s) / bloquée (3 sceaux max)")
L("zy.power.emitter.desc", "§7A Sigilite focus with two uses. §fOff-hand§7: throws your armed seal a few blocks away (no damage). §fMain hand§7: the §btuner§7, the tool that sets every link.",
  "§7Un focus en Sigilite à deux usages. §fMain secondaire§7 : projette ton sceau armé à quelques blocs (aucun dégât). §fMain principale§7 : le §bréglage§7, l'outil qui dose chaque lien.")
L("zy.badge.emitter.use", "§b§lTUNER §8(main hand)\n§fAim at one of your bearers §8→ §7two gauges beside the crosshair\n§f◂ IN §8(left, arrows down) §8→ §7what it sends you: drain, wounds, effects, stats\n§fOUT ▸ §8(right, arrows up) §8→ §7what your network sends it: wounds, effects, pull, erase, reveal\n§fSneak + wheel §8→ §7dose of the lit gauge: 0 · 25 · 50 · 75 · 100 % §8(the wheel alone still changes item)\n§fRight-click §8→ §7next gauge: IN, OUT, OPTION §8(Essence: IN, ARMOR, SPEED, STRENGTH, HEALTH)\n§8The line under the ring shows what the dose does, live.",
  "§b§lRÉGLAGE §8(main principale)\n§fVise un de tes porteurs §8→ §7deux jauges à côté du réticule\n§f◂ ENTRÉE §8(gauche, flèches vers le bas) §8→ §7ce qu'il t'envoie : ponction, blessures, effets, stats\n§fSORTIE ▸ §8(droite, flèches vers le haut) §8→ §7ce que ton réseau lui envoie : blessures, effets, traction, effacement, révélation\n§fAccroupi + molette §8→ §7dosage de la jauge allumée : 0 · 25 · 50 · 75 · 100 % §8(la molette seule change toujours d'objet)\n§fClic droit §8→ §7jauge suivante : ENTRÉE, SORTIE, OPTION §8(Essence : ENTRÉE, ARMURE, VITESSE, FORCE, VIE)\n§8La ligne sous l'anneau montre ce que fait le dosage, en direct.")
L("zy.badge.emitter.launch", "§b§lLAUNCHER §8(off-hand)\n§fCharge your hand §8→ §7right-click the air\n§fThe packet §8→ §7seals (or shatters) the first living being it touches\n§fAlready sealed §8→ §7refreshed at range\n§fCost §8→ §71 packet + Flux\n§fPackets §8→ §7diamonds left of the crosshair, refill over time",
  "§b§lLANCEUR §8(main secondaire)\n§fCharge ta main §8→ §7clic droit dans le vide\n§fLe paquet §8→ §7scelle (ou brise) le premier être vivant touché\n§fDéjà scellé §8→ §7rafraîchi à distance\n§fCoût §8→ §71 paquet + Flux\n§fPaquets §8→ §7losanges à gauche du réticule, se rechargent")
L("zy.badge.emitter.tiers", "§e§lTIERS §8(launcher · tuner reach)\n§fMk I §8(Iron) §8→ §72 packets · 6 blocks · 10 s · 2 Flux · tunes at 12 blocks\n§fMk II §8(Gold) §8→ §73 packets · 8 blocks · 8 s · 2 Flux · 16 blocks\n§fMk III §8(Diamond) §8→ §73 packets · 10 blocks · 7 s · 1.5 Flux · 20 blocks\n§fMk IV §8(Netherite) §8→ §74 packets · 12 blocks · 5 s · 1 Flux · 24 blocks",
  "§e§lPALIERS §8(lanceur · portée du réglage)\n§fMk I §8(fer) §8→ §72 paquets · 6 blocs · 10 s · 2 Flux · règle à 12 blocs\n§fMk II §8(or) §8→ §73 paquets · 8 blocs · 8 s · 2 Flux · 16 blocs\n§fMk III §8(diamant) §8→ §73 paquets · 10 blocs · 7 s · 1,5 Flux · 20 blocs\n§fMk IV §8(netherite) §8→ §74 paquets · 12 blocs · 5 s · 1 Flux · 24 blocs")
L("zy.item.emitter.l2", "Off-hand: launcher · Main hand: tuner · ZyoN only", "Main secondaire : lanceur · Main principale : réglage · ZyoN seulement")
L("zy.item.emitter.l3", "Main hand: aim at a bearer, sneak + wheel = dose, right-click = next gauge.", "Main principale : vise un porteur, accroupi + molette = dosage, clic droit = jauge suivante.")
L("zy.badge.network.duplex", "§b§lLINKS · IN / OUT\n§fEach bearer has two gauges, set with the Link Emitter in the main hand:\n§b IN §8→ §7what it sends into your network (drain, wounds, effects, stats)\n§6 OUT §8→ §7what your network sends to it (wounds, effects, pull, erase, reveal)\n§fEach gauge §8→ §70 · 25 · 50 · 75 · 100 %, both at 0 = link paused\n§8Siphon only has IN; Essence has IN plus one gauge per stat; Momentum, Erase and Reveal only OUT (on / off).",
  "§b§lLIENS · ENTRÉE / SORTIE\n§fChaque porteur a deux jauges, réglées avec l'Émetteur en main principale :\n§b ENTRÉE §8→ §7ce qu'il envoie dans ton réseau (ponction, blessures, effets, stats)\n§6 SORTIE §8→ §7ce que ton réseau lui envoie (blessures, effets, traction, effacement, révélation)\n§fChaque jauge §8→ §70 · 25 · 50 · 75 · 100 %, les deux à 0 = lien en pause\n§8Siphon n'a qu'une ENTRÉE ; Essence a une ENTRÉE plus une jauge par stat ; Élan, Effacer et Révéler qu'une SORTIE (actif / coupé).")

# emitter power: launcher badge + tuner badge
ep = os.path.join(P, "emitter.json"); e_ = jl(ep)
keys = [b["text"].get("translate") for b in e_["badges"]]
if "zy.badge.emitter.launch" not in keys:
    e_["badges"].insert(1, {"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/key.png", "fallback": "origins:textures/gui/badge/isaacfanta/active.png",
                            "text": {"translate": "zy.badge.emitter.launch", "fallback": EN["zy.badge.emitter.launch"]}})
jd(ep, e_)
for n in range(1, 5):
    rp_ = os.path.join(D, "recipe", f"emitter_{n}.json"); r_ = jl(rp_)
    lore = r_["result"]["components"]["minecraft:lore"]
    lore[1] = json.dumps({"translate": "zy.item.emitter.l2", "fallback": EN["zy.item.emitter.l2"], "color": "gray", "italic": False}, ensure_ascii=False)
    lore[2] = json.dumps({"translate": "zy.item.emitter.l3", "fallback": EN["zy.item.emitter.l3"], "color": "dark_gray", "italic": False}, ensure_ascii=False)
    jd(rp_, r_)

# ================================================================== lang files + fallbacks in powers
for fn, src in (("en_us.json", EN), ("fr_fr.json", FR)):
    p = os.path.join(LANG, fn); d_ = jl(p)
    for k in [k for k in d_ if k.startswith("zy.card.")]: del d_[k]
    d_.update(src); jd(p, d_)
def sync(o):
    if isinstance(o, dict):
        if "translate" in o and o["translate"] in EN and "fallback" in o: o["fallback"] = EN[o["translate"]]
        for v in o.values(): sync(v)
    elif isinstance(o, list):
        for v in o: sync(v)
for root, _, files in os.walk(P):
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f); o = jl(p); before = json.dumps(o); sync(o)
            if json.dumps(o) != before: jd(p, o)
print("tuner applied")
