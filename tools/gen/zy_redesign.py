# ZyoN — seal redesign (run AFTER zy_sigils.py, then zy_plate.py; re-runnable on the instance packs):
#  * One link = one seal: IN / OUT are stored per seal (zy.i0 Siphon, zy.i1/o1 Life, zy.i3/o3 Momentum, zy.i4/o4 Alteration,
#    zy.o5 Perception, zy.i6 Transfusion). zy.lin / zy.lout are only the tuner's scratch copy (link/ld, link/sv).
#    The emitter shows one seal of the bearer at a time ("2/3"); right-click after the last gauge goes to its next seal.
#  * Essence -> Transfusion, zero-sum: a bearer GIVES armor, attack or max health (one stat per bearer, OPTION), you receive it
#    (caps +6 armor, +2 attack, +6 health, health from tier 6). Sealed on yourself: you give your stats to your bearers.
#  * Momentum = speed: IN takes up to 30 % of the bearer's speed (zero-sum, you gain at most +30 %), OUT = pull strength,
#    OPTION (per bearer) = pull / push / leash.
#  * Erase + Reveal = one seal, Perception: the mode is per bearer (OPTION), hostile mobs start in Reveal, others in Erase.
#  * Siphon: no more 3-minute lock. The source tires (yield down to 25 %) and recovers when left alone; it is weakened and
#    slowed by IN; when your Flux is full the surplus becomes Absorption (tier 5+) and Resonance. The "stop at" option is gone.
import json, os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
R = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy"); LANG = os.path.join(R, "lang")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def rm(p):
    q = os.path.join(F, p + ".mcfunction")
    if os.path.exists(q): os.remove(q)
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
CUR = "@a[tag=zy.cur,limit=1]"
def lines(p): return rd(p).rstrip("\n").split("\n")

# ================================================================== objectives
CH = {"i0": 0, "i1": 1, "o1": 1, "i3": 3, "o3": 3, "i4": 4, "o4": 4, "o5": 5, "i6": 6}     # per-seal channel -> seal type
NEW = [f"zy.{c}" for c in CH] + ["zy.mm", "zy.xs", "zy.xg", "zy.mg", "zy.mgp", "zy.ovf"]
lp = os.path.join(F, "load.mcfunction"); s = open(lp, encoding="utf-8").read()
s = "\n".join(l for l in s.split("\n") if not re.match(r"scoreboard objectives add zy\.(ew[1-4]|p8|p9|p10|p11) dummy$", l))
for o in NEW:
    if f"add {o} dummy" not in s: s = s.replace("scoreboard objectives add zy.lin dummy", f"scoreboard objectives add zy.lin dummy\nscoreboard objectives add {o} dummy", 1)
open(lp, "w", encoding="utf-8", newline="\n").write(s)
# dead settings: Essence global weights (p8-p11), Siphon stop (p1), Momentum pull/push (p4, now per bearer)
W("rcon/defaults.mcfunction", [l for l in lines("rcon/defaults.mcfunction") if not re.search(r"zy\.p(1|4|8|9|10|11) ", l)])
for f in ("link/opt/p1", "link/opt/p4", "link/optb/p1", "link/optb/p4"): rm(f)

# ================================================================== per-seal channels
W("seal/wear.mcfunction", [l for l in lines("seal/wear.mcfunction") if not re.search(r"zy\.(ew[1-4]|i\d|o\d|mm|xs) matches 0\.\.", l)][:1] + [
    *[f"execute unless score @s zy.{c} matches 0.. run scoreboard players set @s zy.{c} 4" for c in CH],
    "execute unless score @s zy.mm matches 0.. run scoreboard players set @s zy.mm 0",
    "execute unless score @s zy.xs matches 0.. run scoreboard players set @s zy.xs 0"] +
  [l for l in lines("seal/wear.mcfunction")[1:] if not re.search(r"zy\.(ew[1-4]|lin|lout|i\d|o\d|mm|xs) matches 0\.\.", l)])
cl = [l for l in lines("seal/clear.mcfunction") if not re.search(r"reset @s zy\.(ew[1-4]|i\d|o\d|mm|xs)$", l) and "type/essence/unbear" not in l]
cl += [f"scoreboard players reset @s zy.{c}" for c in list(CH) + ["mm", "xs"]] + ["function zy:type/essence/unbear"]
W("seal/clear.mcfunction", cl)
LD = {0: (("lin", "i0"),), 1: (("lin", "i1"), ("lout", "o1")), 3: (("lin", "i3"), ("lout", "o3")), 4: (("lin", "i4"), ("lout", "o4")),
      5: (("lout", "o5"),), 8: (("lout", "o5"),), 6: (("lin", "i6"),)}
W("link/ld.mcfunction", ["# as the bearer in sight: copy the channels of the seal shown (#lt) into the tuner's scratch zy.lin / zy.lout",
                         "scoreboard players set @s zy.lin 0", "scoreboard players set @s zy.lout 0"] +
  [f"execute if score #lt zy.tmp matches {t} run scoreboard players operation @s zy.{a} = @s zy.{b}" for t, pr in LD.items() for a, b in pr])
W("link/sv.mcfunction", ["# as the bearer in sight: write the tuner's scratch back into the seal shown (#lt)"] +
  [f"execute if score #lt zy.tmp matches {t} run scoreboard players operation @s zy.{b} = @s zy.{a}" for t, pr in LD.items() for a, b in pr])

def subst(p, pairs):
    s = rd(p)
    for a, b in pairs: s = re.sub(re.escape(a) + r"(?![\w])", b, s)
    wr(p, s)
for f in ("type/alteration/second", "type/alteration/source", "type/alteration/give"):
    subst(f + ".mcfunction", (("zy.lin", "zy.i4"), ("zy.lout", "zy.o4")))
for f in ("type/life/spread", "type/life/receive"):
    subst(f + ".mcfunction", (("zy.lin", "zy.i1"), ("zy.lout", "zy.o1")))
W("link/val/life.mcfunction", ["# % of each wound this bearer sends into the network / % of its share it takes",
                               "scoreboard players operation #v1 zy.tmp = #rate zy.tmp", "scoreboard players operation #v1 zy.tmp *= @s zy.i1",
                               "scoreboard players operation #v1 zy.tmp /= #k4 zy.tmp", "scoreboard players operation #v2 zy.tmp = @s zy.eff",
                               "scoreboard players operation #v2 zy.tmp *= @s zy.o1", "scoreboard players operation #v2 zy.tmp /= #k4 zy.tmp"])
fc = lines("network/flow_col.mcfunction")
for i, l in enumerate(fc):
    m = re.match(r"execute if entity @s\[tag=zy\.s(\d)\] run scoreboard players operation #e(in|out) zy\.tmp > @s zy\.l(in|out)$", l)
    if m:
        t, ch = int(m.group(1)), m.group(2)
        c = {(0, "in"): "i0", (1, "in"): "i1", (1, "out"): "o1", (3, "in"): "i3", (3, "out"): "o3", (4, "in"): "i4", (4, "out"): "o4",
             (5, "out"): "o5", (8, "out"): "o5", (6, "in"): "i6"}[(t, ch)]
        fc[i] = f"execute if entity @s[tag=zy.s{t}] run scoreboard players operation #e{ch} zy.tmp > @s zy.{c}"
if not any("tag=zy.s3] run scoreboard players operation #ein" in l for l in fc):
    k = [i for i, l in enumerate(fc) if "#ein zy.tmp > @s zy.i6" in l][0]
    fc.insert(k + 1, "execute if entity @s[tag=zy.s3] run scoreboard players operation #ein zy.tmp > @s zy.i3")
W("network/flow_col.mcfunction", fc)

# ================================================================== link/read: which seal is shown, mode, live values
rdl = ["# as the bearer in sight. In: #pk = which of its seals (player's zy.lpk). Out: #lt type, #li / #ln = seal index / count,",
       "# #lm mode, #v1 / #v2 live values for the line under the ring.",
       "function zy:seal/stack",
       "scoreboard players operation #ln zy.tmp = @s zy.stack",
       "execute if score #ln zy.tmp matches ..0 run scoreboard players set #ln zy.tmp 1",
       "execute if score #pk zy.tmp matches ..-1 run scoreboard players set #pk zy.tmp 0",
       "scoreboard players operation #pk zy.tmp %= #ln zy.tmp",
       "scoreboard players set #lt zy.tmp 9", "scoreboard players set #i zy.tmp 0"]
for t in range(9):
    rdl += [f"execute if entity @s[tag=zy.s{t}] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp {t}",
            f"execute if entity @s[tag=zy.s{t}] run scoreboard players add #i zy.tmp 1"]
rdl += ["scoreboard players operation #li zy.tmp = #pk zy.tmp", "scoreboard players add #li zy.tmp 1",
        "scoreboard players set #lm zy.tmp 0",
        "execute if score #lt zy.tmp matches 0 run function zy:link/val/siphon",
        "execute if score #lt zy.tmp matches 1 run function zy:link/val/life",
        f"execute if score #lt zy.tmp matches 2 run scoreboard players operation #v1 zy.tmp = {CUR} zy.rr2",
        "execute if score #lt zy.tmp matches 3 run function zy:link/val/momentum",
        "execute if score #lt zy.tmp matches 4 run scoreboard players operation #v1 zy.tmp = @s zy.i4",
        "execute if score #lt zy.tmp matches 4 run scoreboard players operation #v2 zy.tmp = @s zy.o4",
        "execute if score #lt zy.tmp matches 4 run scoreboard players set #k25 zy.tmp 25",
        "execute if score #lt zy.tmp matches 4 run scoreboard players operation #v1 zy.tmp *= #k25 zy.tmp",
        "execute if score #lt zy.tmp matches 4 run scoreboard players operation #v2 zy.tmp *= #k25 zy.tmp",
        "execute if score #lt zy.tmp matches 5 run scoreboard players set #v1 zy.tmp 6",
        "execute if score #lt zy.tmp matches 6 run function zy:link/val/transfusion"]
W("link/read.mcfunction", rdl)
rm("link/val/essence")

# ================================================================== emitter OPTION: per-bearer options
W("link/opt.mcfunction", [
    "# V + primary key, or the OPTION gauge: option of the seal in sight (network overload when nothing is in sight)",
    "execute if entity @s[tag=zy.cur] run return run function zy:link/opt_do",
    "scoreboard players set #dir zy.tmp 1",
    "tag @s add zy.cur",
    "function zy:link/opt_do",
    "tag @s remove zy.cur"])
W("link/opt_do.mcfunction", [
    "execute if score @s zy.lcard matches 2 run return run function zy:link/opt/p16",
    "execute unless score @s zy.lcard matches 1 run return 0",
    "execute if score @s zy.lct matches 1 run return run function zy:link/opt/p3",
    "execute if score @s zy.lct matches 2 run return run function zy:link/opt/p12",
    "execute if score @s zy.lct matches 4 run return run function zy:link/opt/p6",
    "execute if score @s zy.lct matches 7 run return run function zy:link/opt/p15"] +
  [f"execute if score @s zy.lct matches {t} as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t{t}" for t in (3, 5, 6, 8)] +
  ["playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6"])
TICK = f"playsound zy:ui.tick player {CUR} ~ ~ ~ 0.6 1.5"
W("link/bopt/t3.mcfunction", ["# Momentum mode of this bearer: 0 pull, 1 push, 2 leash",
                              "scoreboard players operation @s zy.mm += #dir zy.tmp",
                              "execute if score @s zy.mm matches 3.. run scoreboard players set @s zy.mm 0",
                              "execute if score @s zy.mm matches ..-1 run scoreboard players set @s zy.mm 2",
                              "particle minecraft:cloud ~ ~0.3 ~ 0.3 0.1 0.3 0.02 8 force", TICK])
W("link/bopt/t6.mcfunction", ["# Transfusion stat of this bearer: 0 armor, 1 attack, 2 max health (tier 6)",
                              "scoreboard players operation @s zy.xs += #dir zy.tmp",
                              f"execute if score @s zy.xs matches 2 if score {CUR} zy.tier matches ..5 if score #dir zy.tmp matches 1 run scoreboard players set @s zy.xs 0",
                              f"execute if score @s zy.xs matches 3.. run scoreboard players set @s zy.xs 0",
                              f"execute if score @s zy.xs matches ..-1 if score {CUR} zy.tier matches ..5 run scoreboard players set @s zy.xs 1",
                              f"execute if score @s zy.xs matches ..-1 run scoreboard players set @s zy.xs 2",
                              "scoreboard players set #new zy.tmp 0", "function zy:type/essence/bset",
                              "particle minecraft:wax_on ~ ~1 ~ 0.3 0.5 0.3 0.5 10 force", TICK])
for a, b in ((5, 8), (8, 5)):
    W(f"link/bopt/t{a}.mcfunction", [
        f"# Perception mode of this bearer: {'erase -> reveal' if a == 5 else 'reveal -> erase'}",
        "execute if entity @s[tag=zy.ghosted] run function zy:type/perception/clean",
        f"tag @s remove zy.s{a}", f"tag @s remove zy.fxp{a}",
        f"scoreboard players set #type zy.tmp {a}", "function zy:ring/remove_type",
        f"tag @s add zy.s{b}", f"tag @s add zy.fxp{b}",
        "function zy:seal/stack", f"scoreboard players set #type zy.tmp {b}", "function zy:ring/add",
        "particle minecraft:electric_spark ~ ~1 ~ 0.3 0.5 0.3 0.1 10 force", TICK])

# ================================================================== Siphon: fatigue instead of a lock, a real effect on the source
yl = ["# as a Siphon source: #g = Flux it gives this second (tenths of a hunger point), fatigue included; #fat = fatigue %",
      "scoreboard players set #g zy.tmp 3",
      "execute if entity @s[type=#zy:hostile] run scoreboard players set #g zy.tmp 5",
      "execute unless entity @s[type=player] if score #g zy.tmp matches ..4 store success score #atk zy.tmp run attribute @s minecraft:generic.attack_damage base get",
      "execute unless entity @s[type=player] if score #g zy.tmp matches ..4 if score #atk zy.tmp matches 1 run scoreboard players set #g zy.tmp 5",
      "execute if entity @s[type=#zy:colossus] run scoreboard players set #g zy.tmp 10",
      "execute store result score #mhp zy.tmp run attribute @s minecraft:generic.max_health get",
      "execute unless entity @s[type=player] if score #mhp zy.tmp matches 100.. run scoreboard players set #g zy.tmp 10",
      "execute if entity @s[type=player] run scoreboard players set #g zy.tmp 5",
      "# capacity before full fatigue: 6 Flux for a calm being, 15 for a dangerous one, a colossus or a player",
      "scoreboard players set #cap zy.tmp 60",
      "execute if score #g zy.tmp matches 5.. run scoreboard players set #cap zy.tmp 150",
      f"scoreboard players operation #g zy.tmp *= {CUR} zy.mul",
      "scoreboard players operation #g zy.tmp *= @s zy.eff",
      "scoreboard players operation #g zy.tmp /= #100 zy.tmp",
      f"execute if score {CUR} zy.a8 matches 1 run scoreboard players operation #g zy.tmp *= #k5 zy.tmp",
      f"execute if score {CUR} zy.a8 matches 1 run scoreboard players operation #g zy.tmp /= #k4 zy.tmp",
      "scoreboard players operation #g zy.tmp *= @s zy.i0",
      "scoreboard players operation #g zy.tmp /= #k4 zy.tmp",
      "# fatigue: yield x (100 - 3/4 of the fatigue %), so a worn-out source still gives a quarter",
      "scoreboard players operation #fat zy.tmp = @s zy.given",
      "scoreboard players operation #fat zy.tmp *= #100 zy.tmp",
      "scoreboard players operation #fat zy.tmp /= #cap zy.tmp",
      "execute if score #fat zy.tmp matches 101.. run scoreboard players set #fat zy.tmp 100",
      "execute if score #fat zy.tmp matches ..-1 run scoreboard players set #fat zy.tmp 0",
      "scoreboard players set #yf zy.tmp 400",
      "scoreboard players operation #yf zy.tmp -= #fat zy.tmp", "scoreboard players operation #yf zy.tmp -= #fat zy.tmp", "scoreboard players operation #yf zy.tmp -= #fat zy.tmp",
      "scoreboard players operation #g zy.tmp *= #yf zy.tmp",
      "# x mul (tenths) x yield (/400) -> tenths of a hunger point",
      "scoreboard players set #k zy.tmp 4000",
      "scoreboard players operation #g zy.tmp /= #k zy.tmp"]
W("type/siphon/yield.mcfunction", yl)
W("type/siphon/second.mcfunction", [
    "# as a Siphon source, every second",
    "function zy:type/siphon/yield",
    "execute if entity @s[tag=zy.resist] run return 0",
    "execute if score @s zy.i0 matches 0 run return 0",
    "# the source pays: Weakness and Slowness for a being (stronger at full IN), Hunger for a player",
    "execute unless entity @s[type=player] if score @s zy.i0 matches 1..3 run effect give @s minecraft:weakness 2 0 true",
    "execute unless entity @s[type=player] if score @s zy.i0 matches 4 run effect give @s minecraft:weakness 2 1 true",
    "execute unless entity @s[type=player] if score @s zy.i0 matches 2..3 run effect give @s minecraft:slowness 2 0 true",
    "execute unless entity @s[type=player] if score @s zy.i0 matches 4 run effect give @s minecraft:slowness 2 1 true",
    "execute if entity @s[type=player] if score @s zy.i0 matches 1..2 run effect give @s minecraft:hunger 2 4 true",
    "execute if entity @s[type=player] if score @s zy.i0 matches 3.. run effect give @s minecraft:hunger 2 9 true",
    f"effect give {CUR} minecraft:regeneration 2 0 true",
    f"scoreboard players add {CUR} zy.sync 1",
    "execute if score #g zy.tmp matches ..0 run return 0",
    f"scoreboard players operation {CUR} zy.res += #g zy.tmp",
    "scoreboard players operation @s zy.given += #g zy.tmp",
    "# feeds you; once your Flux is full the surplus is stored and turns into Absorption (core/second, tier 5+)",
    f"execute if score {CUR} zy.food matches ..19 run scoreboard players operation {CUR} zy.gain += #g zy.tmp",
    f"execute if score {CUR} zy.food matches 20.. run scoreboard players operation {CUR} zy.ovf += #g zy.tmp",
    "particle dust{color:[0.65,0.41,0.94],scale:1.2} ~ ~1 ~ 0.3 0.4 0.3 0 10 force",
    "execute if score #fat zy.tmp matches 75.. run particle minecraft:smoke ~ ~1 ~ 0.25 0.4 0.25 0.01 3 force"])
W("type/siphon/overflow.mcfunction", [
    "# as the ZyoN: 3 Flux of surplus siphoned at full hunger = a shield (Absorption I from tier 5, II at tier 7, 30 s)",
    "execute if score @s zy.tier matches 5..6 run effect give @s minecraft:absorption 30 0 true",
    "execute if score @s zy.tier matches 7.. run effect give @s minecraft:absorption 30 1 true",
    "execute if score @s zy.tier matches 5.. run playsound zy:net.confirm player @s ~ ~ ~ 0.5 1.6",
    "execute if score @s zy.tier matches 5.. run particle minecraft:wax_on ~ ~1 ~ 0.4 0.6 0.4 0.5 12 force",
    "scoreboard players set @s zy.ovf 0"])
W("link/val/siphon.mcfunction", ["# same formula as type/siphon/second: tenths of Flux per second, then the fatigue %",
                                 "function zy:type/siphon/yield",
                                 "scoreboard players operation #v1 zy.tmp = #g zy.tmp",
                                 "scoreboard players operation #v2 zy.tmp = #fat zy.tmp"])
rm("type/siphon/exhaust")
gs = [l for l in lines("global_second.mcfunction") if "zy.drained" not in l and "zy.given" not in l]
gs.insert(1, "execute as @e[scores={zy.given=1..}] unless entity @s[tag=zy.s0,scores={zy.i0=1..}] run scoreboard players remove @s zy.given 1")
W("global_second.mcfunction", gs)
W("seal/place_check.mcfunction", [l for l in lines("seal/place_check.mcfunction") if "msg/drained" not in l])

# ================================================================== Transfusion (old Essence, type 6): zero-sum
ATTR = {0: ("armor", "tx_armor", 600), 1: ("attack_damage", "tx_attack", 200), 2: ("max_health", "tx_health", 600)}
W("type/essence/second.mcfunction", [
    "# as the ZyoN, every second. Transfusion is zero-sum: what one being gains, another loses.",
    "# #ta / #tt / #th = what you gain (hundredths of armor / attack / max health; negative when you give).",
    "attribute @s minecraft:generic.movement_speed modifier remove zy:essence_speed",
    "execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur]",
    "execute if score #n zy.tmp matches 0 if score @s zy.esskeep matches ..0 run return run function zy:type/essence/clean",
    "execute if score #n zy.tmp matches 0 run return 0",
    "scoreboard players set #ta zy.tmp 0", "scoreboard players set #tt zy.tmp 0", "scoreboard players set #th zy.tmp 0",
    "execute if entity @s[tag=zy.s6] run function zy:type/essence/support",
    "execute unless entity @s[tag=zy.s6] run function zy:type/essence/drain",
    "execute unless score #ta zy.tmp = @s zy.earm run function zy:type/essence/update/arm",
    "execute unless score #tt zy.tmp = @s zy.eatk run function zy:type/essence/update/atk",
    "execute unless score #th zy.tmp = @s zy.ehp run function zy:type/essence/update/hp",
    "execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:fireproof] run effect give @s minecraft:fire_resistance 2 0 true",
    "execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:aquatic] run effect give @s minecraft:water_breathing 2 0 true",
    "execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:aquatic] run effect give @s minecraft:dolphins_grace 2 0 true",
    "execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:flying] unless predicate zy:sneaking run effect give @s minecraft:slow_falling 2 0 true"])
W("type/essence/drain.mcfunction", [
    "# you receive: each bearer gives a share of its stat, nearest first, until your cap (+6 armor, +2 attack, +6 health from tier 6)",
    "scoreboard players set #ba zy.tmp 600", "scoreboard players set #bt zy.tmp 200", "scoreboard players set #bh zy.tmp 600",
    "execute if score @s zy.tier matches ..5 run scoreboard players set #bh zy.tmp 0",
    "execute as @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur,sort=nearest] run function zy:type/essence/take"])
tk = ["# as a giving bearer: share = its stat x efficiency x IN/4 x network rate, never more than what is left of your cap",
      "scoreboard players set #x zy.tmp 0"]
for k, (a, mid, cap) in ATTR.items():
    tk.append(f"execute if score @s zy.xs matches {k} store result score #x zy.tmp run attribute @s minecraft:generic.{a} get 100")
tk += ["# what it already gives is part of its real stat",
       "scoreboard players operation #x zy.tmp -= @s zy.xg",
       "execute if score #x zy.tmp matches ..0 run scoreboard players set #x zy.tmp 0",
       "scoreboard players operation #x zy.tmp *= @s zy.eff", "scoreboard players operation #x zy.tmp /= #100 zy.tmp",
       "scoreboard players operation #x zy.tmp *= @s zy.i6", "scoreboard players operation #x zy.tmp /= #k4 zy.tmp",
       "scoreboard players operation #x zy.tmp *= #rate zy.tmp", "scoreboard players operation #x zy.tmp /= #100 zy.tmp"]
for k, b, t in ((0, "#ba", "#ta"), (1, "#bt", "#tt"), (2, "#bh", "#th")):
    tk += [f"execute if score @s zy.xs matches {k} if score #x zy.tmp > {b} zy.tmp run scoreboard players operation #x zy.tmp = {b} zy.tmp",
           f"execute if score @s zy.xs matches {k} run scoreboard players operation {b} zy.tmp -= #x zy.tmp",
           f"execute if score @s zy.xs matches {k} run scoreboard players operation {t} zy.tmp += #x zy.tmp"]
tk += ["scoreboard players set #new zy.tmp 0", "scoreboard players operation #new zy.tmp -= #x zy.tmp",
       "execute unless score #new zy.tmp = @s zy.xg run function zy:type/essence/bset",
       "execute if score #x zy.tmp matches 1.. run particle dust{color:[1.0,0.78,0.22],scale:0.7} ~ ~1 ~ 0.3 0.4 0.3 0 2 force"]
W("type/essence/take.mcfunction", tk)
W("type/essence/support.mcfunction", [
    "# you are sealed with Transfusion yourself: you GIVE. Pool = your own stat x network rate x your IN/4, shared between your",
    "# other Transfusion bearers, nearest first, each up to +6 armor / +2 attack / +6 health (x its IN/4 x efficiency)",
    "execute store result score #pa zy.tmp run attribute @s minecraft:generic.armor get 100",
    "execute store result score #pt zy.tmp run attribute @s minecraft:generic.attack_damage get 100",
    "execute store result score #ph zy.tmp run attribute @s minecraft:generic.max_health get 100",
    "scoreboard players operation #pa zy.tmp -= @s zy.earm", "scoreboard players operation #pt zy.tmp -= @s zy.eatk", "scoreboard players operation #ph zy.tmp -= @s zy.ehp",
    "# you never go below 1 heart of max health or 1 attack",
    "scoreboard players remove #ph zy.tmp 200", "scoreboard players remove #pt zy.tmp 100"] +
  [x for p_ in ("#pa", "#pt", "#ph") for x in (f"scoreboard players operation {p_} zy.tmp *= #rate zy.tmp", f"scoreboard players operation {p_} zy.tmp /= #100 zy.tmp",
                                              f"scoreboard players operation {p_} zy.tmp *= @s zy.i6", f"scoreboard players operation {p_} zy.tmp /= #k4 zy.tmp",
                                              f"execute if score {p_} zy.tmp matches ..-1 run scoreboard players set {p_} zy.tmp 0")] +
  ["execute if score @s zy.tier matches ..5 run scoreboard players set #ph zy.tmp 0",
   "execute as @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur,sort=nearest] run function zy:type/essence/give"])
gv = ["# as a receiving bearer (support mode): it takes up to its cap x IN/4 x efficiency from your pool",
      "scoreboard players set #x zy.tmp 0"]
for k, (a, mid, cap) in ATTR.items(): gv.append(f"execute if score @s zy.xs matches {k} run scoreboard players set #x zy.tmp {cap}")
gv += ["scoreboard players operation #x zy.tmp *= @s zy.i6", "scoreboard players operation #x zy.tmp /= #k4 zy.tmp",
       "scoreboard players operation #x zy.tmp *= @s zy.eff", "scoreboard players operation #x zy.tmp /= #100 zy.tmp"]
for k, p_, t in ((0, "#pa", "#ta"), (1, "#pt", "#tt"), (2, "#ph", "#th")):
    gv += [f"execute if score @s zy.xs matches {k} if score #x zy.tmp > {p_} zy.tmp run scoreboard players operation #x zy.tmp = {p_} zy.tmp",
           f"execute if score @s zy.xs matches {k} run scoreboard players operation {p_} zy.tmp -= #x zy.tmp",
           f"execute if score @s zy.xs matches {k} run scoreboard players operation {t} zy.tmp -= #x zy.tmp"]
gv += ["scoreboard players operation #new zy.tmp = #x zy.tmp",
       "execute unless score #new zy.tmp = @s zy.xg run function zy:type/essence/bset",
       "execute if score #x zy.tmp matches 1.. run particle minecraft:wax_on ~ ~1 ~ 0.3 0.4 0.3 0.3 2 force"]
W("type/essence/give.mcfunction", gv)
bs = ["# as a bearer: its Transfusion modifier becomes #new hundredths (negative = it gives) on the stat zy.xs"] + \
     [f"attribute @s minecraft:generic.{a} modifier remove zy:{mid}" for a, mid, c in ATTR.values()] + \
     ["scoreboard players operation @s zy.xg = #new zy.tmp", "execute if score #new zy.tmp matches 0 run return 0",
      "scoreboard players operation #v zy.tmp = #new zy.tmp", "function zy:util/dec_signed"] + \
     [f"execute if score @s zy.xs matches {k} run function zy:type/essence/apply/{mid} with storage zy:m dec" for k, (a, mid, c) in ATTR.items()]
W("type/essence/bset.mcfunction", bs)
for k, (a, mid, c) in ATTR.items():
    W(f"type/essence/apply/{mid}.mcfunction", [f"$attribute @s minecraft:generic.{a} modifier add zy:{mid} $(s) add_value"])
W("type/essence/unbear.mcfunction", ["# the seal is gone: give back what Transfusion and Momentum took or gave"] +
  [f"attribute @s minecraft:generic.{a} modifier remove zy:{mid}" for a, mid, c in ATTR.values()] +
  ["attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_drain",
   "scoreboard players set @s zy.xg 0", "scoreboard players set @s zy.mg 0"])
for nm, acc, sc_, attr, mid in (("arm", "#ta", "earm", "armor", "essence_armor"), ("atk", "#tt", "eatk", "attack_damage", "essence_strength"),
                                ("hp", "#th", "ehp", "max_health", "essence_health")):
    W(f"type/essence/update/{nm}.mcfunction", [f"attribute @s minecraft:generic.{attr} modifier remove zy:{mid}",
                                               f"scoreboard players operation @s zy.{sc_} = {acc} zy.tmp",
                                               f"scoreboard players operation #v zy.tmp = {acc} zy.tmp",
                                               "execute if score #v zy.tmp matches 0 run return 0",
                                               "function zy:util/dec_signed",
                                               f"function zy:type/essence/apply/{nm} with storage zy:m dec"])
rm("type/essence/update/spd"); rm("type/essence/apply/spd"); rm("type/essence/read")
W("link/val/transfusion.mcfunction", ["# what really flows with this bearer: tenths of the stat; #lm 1 = it receives from you",
                                      "scoreboard players operation #v1 zy.tmp = @s zy.xg",
                                      "execute if score #v1 zy.tmp matches 1.. run scoreboard players set #lm zy.tmp 1",
                                      "execute if score #v1 zy.tmp matches ..-1 run scoreboard players operation #v1 zy.tmp *= #m1 zy.tmp",
                                      "scoreboard players operation #v1 zy.tmp /= #10 zy.tmp"])

# ================================================================== Momentum IN: speed, zero-sum (absolute speed in ten-thousandths)
W("util/dec4.mcfunction", ["# #v (ten-thousandths, >= 0) -> storage zy:m dec.s",
                           "scoreboard players set #k zy.tmp 10000",
                           "scoreboard players operation #w zy.tmp = #v zy.tmp", "scoreboard players operation #w zy.tmp /= #k zy.tmp",
                           "scoreboard players operation #f zy.tmp = #v zy.tmp", "scoreboard players operation #f zy.tmp %= #k zy.tmp",
                           "execute store result storage zy:m dec.w int 1 run scoreboard players get #w zy.tmp",
                           "execute store result storage zy:m dec.f int 1 run scoreboard players get #f zy.tmp",
                           "execute if score #f zy.tmp matches ..9 run return run function zy:util/dec4_p3 with storage zy:m dec",
                           "execute if score #f zy.tmp matches ..99 run return run function zy:util/dec4_p2 with storage zy:m dec",
                           "execute if score #f zy.tmp matches ..999 run return run function zy:util/dec4_p1 with storage zy:m dec",
                           "function zy:util/dec4_p0 with storage zy:m dec"])
for n in range(4): W(f"util/dec4_p{n}.mcfunction", [f'$data modify storage zy:m dec.s set value "$(w).{"0" * n}$(f)"'])
W("type/momentum/second.mcfunction", [
    "# as the ZyoN, every second: each Momentum bearer gives up to 30 % of its speed (x efficiency x IN/4), you gain it,",
    "# nearest first, up to +0.03 (+30 % of a player's walking speed)",
    "scoreboard players set #bs zy.tmp 300", "scoreboard players set #ms zy.tmp 0",
    "execute as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,sort=nearest] run function zy:type/momentum/take",
    "execute unless score #ms zy.tmp = @s zy.mgp run function zy:type/momentum/gain"])
W("type/momentum/take.mcfunction", [
    "scoreboard players set #x zy.tmp 0",
    "execute store result score #x zy.tmp run attribute @s minecraft:generic.movement_speed get 10000",
    "scoreboard players operation #x zy.tmp += @s zy.mg",
    "scoreboard players set #k zy.tmp 30", "scoreboard players operation #x zy.tmp *= #k zy.tmp", "scoreboard players operation #x zy.tmp /= #100 zy.tmp",
    "scoreboard players operation #x zy.tmp *= @s zy.eff", "scoreboard players operation #x zy.tmp /= #100 zy.tmp",
    "scoreboard players operation #x zy.tmp *= @s zy.i3", "scoreboard players operation #x zy.tmp /= #k4 zy.tmp",
    "execute if entity @s[tag=zy.resist] run scoreboard players set #x zy.tmp 0",
    "execute if score #x zy.tmp > #bs zy.tmp run scoreboard players operation #x zy.tmp = #bs zy.tmp",
    "scoreboard players operation #bs zy.tmp -= #x zy.tmp", "scoreboard players operation #ms zy.tmp += #x zy.tmp",
    "execute unless score #x zy.tmp = @s zy.mg run function zy:type/momentum/drain"])
W("type/momentum/drain.mcfunction", ["attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_drain",
                                     "scoreboard players operation @s zy.mg = #x zy.tmp",
                                     "execute if score #x zy.tmp matches 0 run return 0",
                                     "scoreboard players operation #v zy.tmp = #x zy.tmp", "function zy:util/dec4",
                                     "function zy:util/dec_neg with storage zy:m dec",
                                     "function zy:type/momentum/apply_drain with storage zy:m dec"])
W("type/momentum/apply_drain.mcfunction", ["$attribute @s minecraft:generic.movement_speed modifier add zy:momentum_drain $(s) add_value"])
W("type/momentum/gain.mcfunction", ["attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_gain",
                                    "scoreboard players operation @s zy.mgp = #ms zy.tmp",
                                    "execute if score #ms zy.tmp matches 0 run return 0",
                                    "scoreboard players operation #v zy.tmp = #ms zy.tmp", "function zy:util/dec4",
                                    "function zy:type/momentum/apply_gain with storage zy:m dec"])
W("type/momentum/apply_gain.mcfunction", ["$attribute @s minecraft:generic.movement_speed modifier add zy:momentum_gain $(s) add_value"])
W("link/val/momentum.mcfunction", ["# % of its speed this bearer really gives you",
                                   "execute store result score #x zy.tmp run attribute @s minecraft:generic.movement_speed get 10000",
                                   "scoreboard players operation #x zy.tmp += @s zy.mg",
                                   "scoreboard players operation #v1 zy.tmp = @s zy.mg", "scoreboard players operation #v1 zy.tmp *= #100 zy.tmp",
                                   "execute if score #x zy.tmp matches 1.. run scoreboard players operation #v1 zy.tmp /= #x zy.tmp",
                                   "execute if score #x zy.tmp matches ..0 run scoreboard players set #v1 zy.tmp 0"])

# ================================================================== core/second, upkeep: new channels, Perception, overflow, Momentum
cs = lines("core/second.mcfunction")
cs = [l for l in cs if "type/perception/" not in l and "type/momentum/second" not in l and "type/siphon/overflow" not in l]
k = cs.index("function zy:type/essence/second")
cs[k:k] = ["execute as @e[tag=zy.mine,tag=zy.s5,scores={zy.o5=1..}] run function zy:type/perception/erase",
           "execute as @e[tag=zy.mine,tag=zy.ghosted] unless entity @s[tag=zy.s5,scores={zy.o5=1..}] run function zy:type/perception/clean",
           "execute as @e[tag=zy.mine,tag=zy.s8,tag=!zy.resist,scores={zy.o5=1..}] run function zy:type/perception/reveal",
           "function zy:type/momentum/second",
           "execute if score @s zy.ovf matches 30.. run function zy:type/siphon/overflow"]
W("core/second.mcfunction", cs)
up = []
for t in (1, 2, 3, 4):
    up += [f"execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s{t}]", "scoreboard players operation @s zy.cost += #c zy.tmp"]
up += ["# Perception: 0.1 Flux/s per bearer; staying erased costs 0.5 more (0.6 Flux/s)",
       "execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5]", "scoreboard players operation @s zy.cost += #c zy.tmp",
       "execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5,scores={zy.o5=1..}]",
       "scoreboard players operation #c zy.tmp *= #k5 zy.tmp", "scoreboard players operation @s zy.cost += #c zy.tmp",
       "# Transfusion and Reveal: 0.2 Flux/s per bearer",
       "execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s6]", "scoreboard players operation @s zy.cost += #c zy.tmp", "scoreboard players operation @s zy.cost += #c zy.tmp",
       "execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s8]", "scoreboard players operation @s zy.cost += #c zy.tmp", "scoreboard players operation @s zy.cost += #c zy.tmp"]
W("core/upkeep.mcfunction", [l for l in up if l])

# ================================================================== Perception = one seal (5); Reveal (8) is its second mode
for nm, d in (("next", "add"), ("prev", "remove")):
    cy = lines(f"core/cycle_{nm}_step.mcfunction")
    cy = [l.replace("matches 9.. run scoreboard players set @s zy.sel 0", "matches 8.. run scoreboard players set @s zy.sel 0")
           .replace("matches ..-1 run scoreboard players set @s zy.sel 8", "matches ..-1 run scoreboard players set @s zy.sel 7")
          for l in cy if "msg/select/reveal" not in l]
    W(f"core/cycle_{nm}_step.mcfunction", cy)
sw = lines("core/swap.mcfunction")
if not any("zy.last matches 8" in l for l in sw):
    sw.insert(1, "execute if score @s zy.last matches 8 run scoreboard players set @s zy.last 5")
W("core/swap.mcfunction", sw)
W("core/announce.mcfunction", [l.replace("matches 8 run return run function zy:msg/select/reveal", "matches 8 run return run function zy:msg/select/erase") for l in lines("core/announce.mcfunction")])
ap = lines("seal/apply.mcfunction")
ap = [l for l in ap if "zy.sel matches 5 " not in l]
k = [i for i, l in enumerate(ap) if "zy.sel matches 6 run function zy:seal/apply/essence" in l][0]
ap[k:k] = [f"execute if score {CUR} zy.sel matches 5 unless entity @s[type=#zy:hostile] run function zy:seal/apply/erase",
           f"execute if score {CUR} zy.sel matches 5 if entity @s[type=#zy:hostile] run function zy:seal/apply/reveal"]
W("seal/apply.mcfunction", ap)
for f, who in (("seal/has_it", "@e[tag=zy.tgt,tag=zy.s8]"), ("seal/has_it_self", "@s[tag=zy.s8]")):
    h = lines(f + ".mcfunction")
    sel = "@s zy.sel" if f == "seal/has_it" else f"{CUR} zy.sel"
    extra = f"execute if score {sel} matches 5 if entity {who} run scoreboard players set #d zy.tmp 1"
    if extra not in h: h.append(extra)
    W(f + ".mcfunction", h)
pc = lines("seal/place_check.mcfunction")
pc = [re.sub(r"unless score @s zy\.sel matches 1 unless score @s zy\.sel matches 4 .*?run return run function zy:msg/not_self",
             "unless score @s zy.sel matches 1 unless score @s zy.sel matches 4 unless score @s zy.sel matches 5 unless score @s zy.sel matches 6 unless score @s zy.sel matches 7 run return run function zy:msg/not_self", l) for l in pc]
W("seal/place_check.mcfunction", pc)

# ================================================================== the seal dial ignores sneak + wheel while the Emitter tunes
NOTUNE = {"type": "apoli:resource", "resource": "zy:hud/tune_v", "comparison": "<", "compare_to": 1000000}
for f in ("cycle_next.json", "cycle_prev.json"):
    p_ = os.path.join(P, f); o_ = jl(p_); c_ = o_["condition"]["conditions"]
    if NOTUNE not in c_: c_.append(NOTUNE)
    jd(p_, o_)

# ================================================================== texts
L("zy.hud.dial.essence", "TRANSFUSION", "TRANSFUSION"); L("zy.hud.note.link.essence", "LINKED ▸ TRANSFUSION", "LIÉ ▸ TRANSFUSION")
L("zy.hud.note.sel.essence", "SEAL ▸ TRANSFUSION", "SCEAU ▸ TRANSFUSION")
L("zy.hud.dial.erase", "PERCEPTION", "PERCEPTION"); L("zy.hud.note.sel.erase", "SEAL ▸ PERCEPTION", "SCEAU ▸ PERCEPTION")
L("zy.hud.note.msg.source_drained", "SOURCE WORN OUT · LET IT REST", "SOURCE ÉPUISÉE · LAISSE-LA SOUFFLER")
L("zy.badge.seal.essence", "§e▸ Transfusion, tier 5 §8│ §7a bearer §fgives§7 you its armor or attack (health from tier 6): what you gain, it loses. +6 armor, +2 attack, +6 health at most. Sealed on yourself, you give your own stats to your bearers. Tier 7: their traits.",
  "§e▸ Transfusion, palier 5 §8│ §7un porteur te §fcède§7 son armure ou son attaque (sa vie au palier 6) : ce que tu gagnes, il le perd. Au plus +6 armure, +2 attaque, +6 PV. Scellée sur toi, tu donnes tes stats à tes porteurs. Palier 7 : leurs traits.")
L("zy.badge.seal.siphon", "§5▸ Siphon §8│ §7feeds you and regenerates you. The source is weakened and slowed, and tires: its yield drops to a quarter, then comes back when you let it rest. Full Flux: the surplus turns into Absorption (tier 5+) and Resonance.",
  "§5▸ Siphon §8│ §7te nourrit et te régénère. La source est affaiblie et ralentie, et se fatigue : son rendement tombe au quart, puis revient si tu la laisses souffler. Flux plein : le surplus devient Absorption (palier 5+) et Résonance.")
L("zy.badge.seal.momentum", "§9▸ Momentum, tier 2 §8│ §7IN: you take up to 30 % of its speed (it slows, you speed up, +30 % max). OUT: pull strength. OPTION: pull, push or leash (kept 3-6 m away). Never hits. Tier 4: slingshot on shatter. Tier 6: sneak mid-air to lift them.",
  "§9▸ Élan, palier 2 §8│ §7ENTRÉE : tu prends jusqu'à 30 % de sa vitesse (il ralentit, tu accélères, +30 % max). SORTIE : force de traction. OPTION : attirer, repousser ou laisse (gardé entre 3 et 6 m). Ne frappe jamais. Palier 4 : fronde en brisant. Palier 6 : accroupi en l'air, tu les soulèves.")
L("zy.badge.seal.erase", "§f▸ Perception, tier 4 §8│ §7one seal, two modes (OPTION, per bearer). §fErase§7: invisible, ghost team, cannot rush (0.6 Flux/s). §fReveal§7: glows, invisibility removed. A hostile mob starts in Reveal, anything else in Erase.",
  "§f▸ Perception, palier 4 §8│ §7un sceau, deux modes (OPTION, par porteur). §fEffacer§7 : invisible, équipe fantôme, ne peut plus foncer (0,6 Flux/s). §fRévéler§7 : brille, plus d'invisibilité. Un monstre hostile commence en Révéler, le reste en Effacer.")
L("zy.badge.seal.reveal", "§b▸ Perception · Reveal §8│ §7the second mode of Perception: the bearer glows and loses invisibility. Switch with the OPTION gauge.",
  "§b▸ Perception · Révéler §8│ §7le second mode de Perception : le porteur brille et perd son invisibilité. Bascule avec la jauge OPTION.")
L("zy.badge.seals.t24", "§b§lTIERS 2-4\n§f§9Momentum §8→ §7takes speed, pulls / pushes / leashes (T4 slingshot)\n§f§aAlteration §8→ §7shared effects (T5 + fire)\n§f§fPerception §8→ §7erase or reveal, per bearer",
  "§b§lPALIERS 2-4\n§f§9Élan §8→ §7prend la vitesse, attire / repousse / laisse (P4 fronde)\n§f§aAltération §8→ §7effets partagés (P5 + feu)\n§f§fPerception §8→ §7effacer ou révéler, par porteur")
L("zy.badge.seals.t56", "§b§lTIERS 5-7\n§f§eTransfusion §8→ §7armor, attack (T6 health), zero-sum\n§f§dAnchor §8→ §7recall (T7 swap)",
  "§b§lPALIERS 5-7\n§f§eTransfusion §8→ §7armure, attaque (P6 vie), à somme nulle\n§f§dAncre §8→ §7rappel (P7 échange)")
L("zy.badge.place.self", "§b▸ INPUT §8│ §7Sneak + tap: seal yourself (Life, Alteration, Perception, Transfusion and Anchor only).",
  "§b▸ COMMANDE §8│ §7Accroupi + appui : te sceller toi-même (Vie, Altération, Perception, Transfusion et Ancre uniquement).")
L("zy.badge.place.rules", "§d§lRULES\n§fAlready sealed §8→ §7regenerated\n§fMagic resistance §8→ §7may reject (½ MR)\n§fOn yourself §8→ §7Life, Alteration, Perception, Transfusion, Anchor",
  "§d§lRÈGLES\n§fDéjà scellé §8→ §7régénéré\n§fRésistance magique §8→ §7peut rejeter (½ RM)\n§fSur toi §8→ §7Vie, Altération, Perception, Transfusion, Ancre")
L("zy.badge.shatter.release", "§d▸ DATA §8│ §7Life: stored wounds · Momentum: slingshot · Perception: exposed and blinded · Transfusion: kept 10 s · Anchor: recall or swap.",
  "§d▸ DONNÉES §8│ §7Vie : blessures stockées · Élan : fronde · Perception : exposé et aveuglé · Transfusion : gardée 10 s · Ancre : rappel ou échange.")
L("zy.hudguide.C", "§bArc ↖ · charged hand (§bseal§7/§6shatter§7), then §eTransfusion kept", "§bArc ↖ · main chargée (§bsceau§7/§6briser§7), puis §eTransfusion gardée")
L("zy.badge.console.params", "§d§lOPTIONS §8(emitter, OPTION gauge)\n§f§cLife §8→ §7you linked / isolated\n§f§6Relay §8→ §7range 50 / 75 / 100 %\n§f§9Momentum §8→ §7pull / push / leash §8(per bearer)\n§f§aAlteration §8→ §7harmful (+ fire) / beneficial / all\n§f§fPerception §8→ §7erase / reveal §8(per bearer)\n§f§eTransfusion §8→ §7armor / attack / health §8(per bearer)\n§f§dAnchor §8→ §7recall / swap\n§fNetwork §8→ §7overload allowed (a 4th seal on one being makes it explode after 2 s) / blocked (3 seals max)",
  "§d§lOPTIONS §8(émetteur, jauge OPTION)\n§f§cVie §8→ §7toi lié / isolé\n§f§6Relais §8→ §7portée 50 / 75 / 100 %\n§f§9Élan §8→ §7attirer / repousser / laisse §8(par porteur)\n§f§aAltération §8→ §7néfastes (+ feu) / bénéfiques / tous\n§f§fPerception §8→ §7effacer / révéler §8(par porteur)\n§f§eTransfusion §8→ §7armure / attaque / vie §8(par porteur)\n§f§dAncre §8→ §7rappel / échange\n§fRéseau §8→ §7surcharge autorisée (un 4e sceau sur un même être le fait exploser au bout de 2 s) / bloquée (3 sceaux max)")
L("zy.badge.emitter.use", "§b§lTUNER §8(main hand)\n§fAim at one of your bearers §8→ §7two gauges beside the crosshair\n§f◂ IN §8(left, arrows down) §8→ §7what it sends you: drain, wounds, effects, speed, stats\n§fOUT ▸ §8(right, arrows up) §8→ §7what your network sends it: wounds, effects, pull, erase, reveal\n§fSneak + wheel §8→ §7dose of the lit gauge: 0 · 25 · 50 · 75 · 100 % §8(the wheel alone still changes item)\n§fRight-click §8→ §7next gauge (IN, OUT, OPTION), then the bearer's next seal §8(\"2/3\" under the ring)\n§8Each seal has its own gauges. The line under the ring shows what the dose does, live.",
  "§b§lRÉGLAGE §8(main principale)\n§fVise un de tes porteurs §8→ §7deux jauges à côté du réticule\n§f◂ ENTRÉE §8(gauche, flèches vers le bas) §8→ §7ce qu'il t'envoie : ponction, blessures, effets, vitesse, stats\n§fSORTIE ▸ §8(droite, flèches vers le haut) §8→ §7ce que ton réseau lui envoie : blessures, effets, traction, effacement, révélation\n§fAccroupi + molette §8→ §7dosage de la jauge allumée : 0 · 25 · 50 · 75 · 100 % §8(la molette seule change toujours d'objet)\n§fClic droit §8→ §7jauge suivante (ENTRÉE, SORTIE, OPTION), puis le sceau suivant du porteur §8(« 2/3 » sous l'anneau)\n§8Chaque sceau a ses propres jauges. La ligne sous l'anneau montre ce que fait le dosage, en direct.")
L("zy.item.emitter.l3", "Main hand: aim at a bearer, sneak + wheel = dose, right-click = next gauge / seal.", "Main principale : vise un porteur, accroupi + molette = dosage, clic droit = jauge / sceau suivant.")
L("zy.badge.network.duplex", "§b§lLINKS · IN / OUT\n§fEach seal has its own two gauges, set with the Link Emitter in the main hand:\n§b IN §8→ §7what the bearer sends into your network (drain, wounds, effects, speed, stats)\n§6 OUT §8→ §7what your network sends to it (wounds, effects, pull, erase, reveal)\n§fEach gauge §8→ §70 · 25 · 50 · 75 · 100 %\n§8Two seals on one being are tuned apart. Siphon and Transfusion only have IN; Perception only OUT (on / off).",
  "§b§lLIENS · ENTRÉE / SORTIE\n§fChaque sceau a ses deux jauges, réglées avec l'Émetteur en main principale :\n§b ENTRÉE §8→ §7ce que le porteur envoie dans ton réseau (ponction, blessures, effets, vitesse, stats)\n§6 SORTIE §8→ §7ce que ton réseau lui envoie (blessures, effets, traction, effacement, révélation)\n§fChaque jauge §8→ §70 · 25 · 50 · 75 · 100 %\n§8Deux sceaux sur un même être se règlent séparément. Siphon et Transfusion n'ont qu'une ENTRÉE ; Perception qu'une SORTIE (actif / coupé).")

def fixname(v):   # remaining mentions of the old names in other texts
    for a, b in (("Essence", "Transfusion"), ("ESSENCE", "TRANSFUSION"), ("Erase and Reveal", "Perception"), ("Effacer et Révéler", "Perception")):
        v = v.replace(a, b)
    return v
for fn, src in (("en_us.json", EN), ("fr_fr.json", FR)):
    p = os.path.join(LANG, fn); d_ = jl(p)
    for k_ in list(d_):
        if k_.startswith("zy.") and isinstance(d_[k_], str): d_[k_] = fixname(d_[k_])
    for k_ in [k_ for k_ in d_ if k_.startswith("zy.tune.ess.") or k_ in ("zy.tune.stop", "zy.tune.flux")]: del d_[k_]
    d_.update(src); jd(p, d_)
EN_ALL = jl(os.path.join(LANG, "en_us.json"))
def sync(o):
    if isinstance(o, dict):
        if "translate" in o and o["translate"] in EN_ALL and "fallback" in o: o["fallback"] = EN_ALL[o["translate"]]
        for v in o.values(): sync(v)
    elif isinstance(o, list):
        for v in o: sync(v)
for root, _, files in os.walk(D):
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f); o_ = jl(p); before = json.dumps(o_); sync(o_)
            if json.dumps(o_) != before: jd(p, o_)
print("redesign applied")
