# ZyoN — links: default channels, distance, shatter (run AFTER zy_fixes.py, before zy_doc.py; re-runnable, idempotent).
#  1. Channels: every gauge of a new bearer is set to 100 % at once (seal/chan). Reading an unset score with
#     « scoreboard players operation » creates it at 0: the link display did that before seal/wear could set the 4,
#     so a fresh Siphon or Life link stayed closed.
#  2. Distance: wider link range (RANGE), tension of a link (zy.ten 0..2), longer launcher / remote contact / aim.
#  3. Shatter: one effect per seal (type/<seal>/release), stronger on a stretched link (#tn = 10, 15, 20 tenths).
#  4. Bearers do not despawn (seal/keep), modded hostiles are recognised (util/foe), lag no longer fakes a teleport.
#  6. Large modpacks (New Dawn logs, 02/01/2027): no whole-player NBT read every tick, backlash never kills, modded
#     monsters recognised everywhere, one pact message per network, the third key is announced with its real binding.
#  5. Dial padlocks leave the moment a Print is acquired; Resonance is introduced once, when it first moves.
import json, os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
ROOT = os.path.join(INST, "datapacks", "ZyoN")
D = os.path.join(ROOT, "data", "zy"); F = os.path.join(D, "function"); LANG = os.path.join(ROOT, "assets", "zy", "lang")
def rd(p): return open(os.path.join(F, p + ".mcfunction"), encoding="utf-8").read()
def wr(p, s):
    q = os.path.join(F, p + ".mcfunction"); os.makedirs(os.path.dirname(q), exist_ok=True)
    open(q, "w", encoding="utf-8", newline="\n").write(s)
def W(p, *l): wr(p, "\n".join(l) + "\n")
def sub(p, old, new):
    s = rd(p)
    if new in s: return
    assert old in s, (p, old); wr(p, s.replace(old, new, 1))
def after(p, anchor, new): sub(p, anchor + "\n", anchor + "\n" + new + "\n")
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(o, ensure_ascii=False, indent=2))
CUR = "@a[tag=zy.cur,limit=1]"

s = rd("load")
for c, o in (("sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.", "zy.ten"),
             ("sur une source : Flux déjà donné au moment de la pose du sceau (la rupture du Siphon ne compte que la suite).", "zy.gv0"),
             ("1 quand la Résonance a été présentée au joueur (une seule fois).", "zy.rtu")):
    if f"objectives add {o} " not in s: s = s.rstrip("\n") + f"\n# {o} : {c}\nscoreboard objectives add {o} dummy\n"
wr("load", s)

# ------------------------------------------------------------------ 1. channels
CH = ("i0", "i1", "o1", "i3", "o3", "i4", "o4", "o5", "i6")
W("seal/chan", *[f"scoreboard players set @s zy.{c} 4" for c in CH], "tag @s add zy.chn")
wr("seal/new", re.sub(r"(zy\.ten 0\n)(execute if entity @s\[type=!player\] if data)", r"\1function zy:util/foe\n\2", rd("seal/new")))
after("seal/new", "scoreboard players set @s zy.over 0",
      "function zy:seal/chan\nscoreboard players operation @s zy.gv0 = @s zy.given\nscoreboard players set @s zy.ten 0\nfunction zy:util/foe\n"
      "execute if entity @s[type=!player] if data entity @s {PersistenceRequired:0b} run function zy:seal/keep")
L0 = "execute unless score @s zy.integ matches -100000.. run scoreboard players set @s zy.integ 120"
wr("seal/wear", rd("seal/wear").replace("execute unless entity @s[tag=zy.chn] run function zy:seal/chan\n", ""))
after("seal/wear", L0, "execute unless entity @s[tag=zy.chn] run function zy:seal/chan")
# the fatigue of a source outlives its seal: shattering it is not a way to refill it
for p in ("seal/new", "seal/clear"): wr(p, rd(p).replace("scoreboard players set @s zy.given 0\n", "scoreboard players add @s zy.given 0\n"))

# ------------------------------------------------------------------ 4. bearers, hostiles, lag
W("seal/keep", "data modify entity @s PersistenceRequired set value 1b", "tag @s add zy.keep")
W("seal/unkeep", "data modify entity @s PersistenceRequired set value 0b", "tag @s remove zy.keep")
after("seal/clear", "tag @s remove zy.m", "tag @s remove zy.chn\ntag @s remove zy.foe\nscoreboard players reset @s zy.ten\nscoreboard players reset @s zy.gv0\n"
      "execute if entity @s[tag=zy.keep] run function zy:seal/unkeep")
W("util/foe", "tag @s remove zy.foe", "execute if entity @s[type=player] run return 0",
  "execute if data entity @s Owner run return 0",
  "execute if entity @s[type=#zy:calm] run return 0",
  "execute if entity @s[type=#zy:hostile] run return run tag @s add zy.foe",
  "execute if entity @s[type=minecraft:ender_dragon] run return run tag @s add zy.foe",
  "execute store success score #atk zy.tmp run attribute @s minecraft:generic.attack_damage base get",
  "execute if score #atk zy.tmp matches 1 run tag @s add zy.foe")
CALM = ("wolf cat ocelot fox bee axolotl dolphin goat panda polar_bear iron_golem snow_golem frog rabbit llama trader_llama "
        "parrot turtle allay camel horse donkey mule sniffer armadillo skeleton_horse zombie_horse villager wandering_trader").split()
T = os.path.join(D, "tags", "entity_type")
jd(os.path.join(T, "calm.json"), {"values": ["minecraft:" + c for c in CALM]})
h = jl(os.path.join(T, "hostile.json"))
for t in ("#minecraft:skeletons", "#minecraft:zombies", "#minecraft:illager", "#minecraft:raiders"):
    if not any(isinstance(v, dict) and v["id"] == t for v in h["values"]): h["values"].append({"id": t, "required": False})
jd(os.path.join(T, "hostile.json"), h)
s = rd("seal/apply")
s = s.replace("zy.sel matches 5 unless entity @s[type=#zy:hostile] run", "zy.sel matches 5 unless entity @s[tag=zy.foe] run")
s = s.replace("zy.sel matches 5 if entity @s[type=#zy:hostile] run", "zy.sel matches 5 if entity @s[tag=zy.foe] run")
assert s.count("tag=zy.foe") == 2; wr("seal/apply", s)
wr("type/life/spread", rd("type/life/spread").replace("@s[type=!#zy:hostile,tag=!zy.cur]", "@s[type=!#zy:hostile,tag=!zy.foe,tag=!zy.cur]"))
# a frozen server handles many moves in one tick: only a long horizontal jump, on foot, is a teleport
s = rd("multi/react/tp_cmp").replace("scoreboard players operation #dx zy.tmp += #dy zy.tmp\n", "").replace("#dx zy.tmp matches 12..", "#dx zy.tmp matches 16..")
g = ("execute if score #dx zy.tmp matches 16.. on vehicle run scoreboard players set #dx zy.tmp 0\n"
     "execute if score #dx zy.tmp matches 16.. if entity @s[nbt={FallFlying:1b}] run scoreboard players set #dx zy.tmp 0\n")
g2 = g.replace("if entity @s[nbt={FallFlying:1b}]", "if predicate zy:flying")
if g2 in s: g = g2
if g not in s: s = s.replace("execute if score #dx zy.tmp matches 16.. run tag", g + "execute if score #dx zy.tmp matches 16.. run tag", 1)
assert g in s; wr("multi/react/tp_cmp", s)
sub("core/beat", "scoreboard players set @s zy.alive 40", "scoreboard players set @s zy.alive 100")

# ------------------------------------------------------------------ 2. distance
RANGE = [16, 24, 28, 32, 40, 48, 56, 64]
s = rd("core/stats")
for t, r in enumerate(RANGE):
    s, n = re.subn(rf"(zy\.tier matches {t} run scoreboard players set @s zy\.range )\d+", rf"\g<1>{r}", s); assert n == 1
s, n = re.subn(r"(zy\.a4 matches 1 run scoreboard players add @s zy\.range )\d+", r"\g<1>8", s); assert n == 1
wr("core/stats", s)
s = rd("emitter/tick")
for t, r in enumerate((20, 28, 36, 48), 1):
    s, n = re.subn(rf"(zy\.etier matches {t} run scoreboard players set #erng zy\.tmp )\d+", rf"\g<1>{r}", s); assert n == 1
wr("emitter/tick", s)
sub("aim/remote_step", "matches ..23 positioned", "matches ..39 positioned")
sub("aim/step", "matches ..95 positioned", "matches ..191 positioned")
# tension, every second, from the distance to the ZyoN: thirds of its range
W("network/tension", "scoreboard players set @e[tag=zy.live,tag=!zy.cur] zy.ten 0",
  "$scoreboard players set @e[tag=zy.live,tag=!zy.cur,distance=$(t1)..] zy.ten 1",
  "$scoreboard players set @e[tag=zy.live,tag=!zy.cur,distance=$(t2)..] zy.ten 2")
sub("network/links", "scoreboard players set @s zy.sigmin 100\n",
    "execute store result storage zy:m r.t1 int 0.34 run scoreboard players get @s zy.range\n"
    "execute store result storage zy:m r.t2 int 0.67 run scoreboard players get @s zy.range\n"
    "function zy:network/tension with storage zy:m r\nscoreboard players set @s zy.sigmin 100\n")
sub("network/signal", "scoreboard players add @s zy.sig 100\n", "scoreboard players add @s zy.sig 100\n"
    "execute if score @s zy.ten matches 1 run scoreboard players remove @s zy.sig 5\n"
    "execute if score @s zy.ten matches 2 run scoreboard players remove @s zy.sig 15\n")
# cables: 40 steps at most whatever the length (the step grows with the distance)
W("network/step_len", 'data modify storage zy:m ls set value {st:"0.6",e:"0.8"}',
  *[f'execute unless entity @e[tag=zy.up,distance=..{d}] run data modify storage zy:m ls set value {{st:"{a}",e:"{b}"}}'
    for d, a, b in ((24, 1.2, 0.9), (48, 2.4, 1.5), (96, 3.6, 2.1))])
for p, fn in (("network/cable_step", "cable_step"), ("network/flow_step", "flow_step")):
    s = rd(p); m = re.search(r"^\$?execute if score #b zy\.tmp matches 1\.\. .*$", s, re.M)
    wr(p, s.replace(m.group(0), "$execute if score #b zy.tmp matches 1.. unless entity @e[tag=zy.up,distance=..$(e)] "
                    f"positioned ^ ^ ^$(st) run function zy:network/{fn} with storage zy:m ls"))
for p, fn in (("network/cable", "cable_step"), ("network/flow_link", "flow_step")):
    s = rd(p).replace("scoreboard players set #b zy.tmp 64\n", "function zy:network/step_len\nscoreboard players set #b zy.tmp 42\n")
    s = re.sub(rf"run function zy:network/{fn}$", f"run function zy:network/{fn} with storage zy:m ls", s, flags=re.M)
    assert "step_len" in s and "with storage zy:m ls" in s; wr(p, s)

# ------------------------------------------------------------------ 3. shatter
DUST = {"siphon": "0.65,0.41,0.94", "life": "0.94,0.25,0.28", "relay": "1.00,0.59,0.16", "momentum": "0.25,0.61,1.00",
        "alteration": "0.38,0.86,0.38", "erase": "0.25,0.91,0.91", "essence": "1.00,0.78,0.22", "anchor": "0.91,0.31,0.91"}
def dust(k, n=40, sp="0.5 0.7 0.5", sc=1.8): return f"particle minecraft:dust{{color:[{DUST[k]}],scale:{sc}}} ~ ~1 ~ {sp} 0 {n} normal"
NEAR = "type=!#zy:inert,type=!player,tag=!zy.m"
def foes(r, *run): return [f"execute as @e[distance=..{r},{NEAR}] run function zy:util/foe"] + \
    [f"execute as @e[distance=..{r},{NEAR},tag=zy.foe] at @s run {c}" for c in run]
W("type/siphon/release",
  "scoreboard players operation #rb zy.tmp = @s zy.given", "scoreboard players operation #rb zy.tmp -= @s zy.gv0",
  # only what this seal drew counts, so sealing and shattering a tired source again gives nothing
  "execute if score #rb zy.tmp matches ..0 run scoreboard players set #rb zy.tmp 0", "scoreboard players operation #rb zy.tmp *= #tn zy.tmp",
  "scoreboard players set #k zy.tmp 40", "scoreboard players operation #rb zy.tmp /= #k zy.tmp",
  "execute if score #rb zy.tmp matches 61.. run scoreboard players set #rb zy.tmp 60",
  f"scoreboard players operation {CUR} zy.gain += #rb zy.tmp",
  f"execute if score #rb zy.tmp matches 10.. run effect give {CUR} minecraft:regeneration 4 1 true",
  "execute if entity @s[type=!player] run effect give @s minecraft:slowness 4 3 true",
  "execute if entity @s[type=!player] run effect give @s minecraft:weakness 4 1 true",
  "execute if entity @s[type=player] run effect give @s minecraft:hunger 4 4 true",
  "function zy:fx/scan/siphon", dust("siphon"), "particle minecraft:soul ~ ~1 ~ 0.3 0.6 0.3 0.06 16 normal",
  f"execute at {CUR} run particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.6 0.3 0.1 40 normal",
  "playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1.5 0.8")
s = rd("type/life/release")
t = "scoreboard players operation #v zy.tmp *= #tn zy.tmp\nscoreboard players operation #v zy.tmp /= #10 zy.tmp\n"
if t not in s: s = s.replace("scoreboard players operation #v zy.tmp *= #k zy.tmp\n", "scoreboard players operation #v zy.tmp *= #k zy.tmp\n" + t, 1)
f = ("function zy:fx/scan/life\nparticle minecraft:damage_indicator ~ ~1 ~ 0.3 0.5 0.3 0.2 10 normal\n"
     "playsound minecraft:entity.warden.heartbeat player @a ~ ~ ~ 1.5 1.3\n")
if f not in s: s = s.replace("scoreboard players operation #v zy.tmp = @s zy.acc\n", f + "scoreboard players operation #v zy.tmp = @s zy.acc\n", 1)
assert t in s and f in s; wr("type/life/release", s)
W("type/relay/release",
  # the other links get 30 s back, the hostiles around take the discharge (4 damage, 6 or 8 on a stretched link)
  "tag @s add zy.rsrc", "execute as @e[tag=zy.mine,tag=!zy.rsrc] run function zy:type/relay/mend", "tag @s remove zy.rsrc",
  "scoreboard players set #rd zy.tmp 4", "scoreboard players operation #rd zy.tmp *= #tn zy.tmp",
  "scoreboard players operation #rd zy.tmp /= #10 zy.tmp", "execute store result storage zy:m b.d int 1 run scoreboard players get #rd zy.tmp",
  *foes(6, "function zy:type/relay/arc with storage zy:m b"),
  "function zy:fx/scan/relay", dust("relay", 40, "1.2 0.6 1.2"), "particle minecraft:electric_spark ~ ~1 ~ 1.5 0.6 1.5 0.5 60 normal",
  "playsound minecraft:item.trident.thunder player @a ~ ~ ~ 0.5 1.8")
W("type/relay/mend", "scoreboard players add @s zy.integ 30", "execute if score @s zy.integ matches 121.. run scoreboard players set @s zy.integ 120",
  "execute at @s run particle minecraft:wax_on ~ ~1 ~ 0.3 0.5 0.3 0.5 8 normal")
W("type/relay/arc", f"$damage @s $(d) zy:overload by {CUR}", "effect give @s minecraft:slowness 2 1 true",
  "particle minecraft:electric_spark ~ ~1 ~ 0.2 0.5 0.2 0.3 16 normal", "particle minecraft:end_rod ~ ~1 ~ 0.1 0.4 0.1 0.02 4 normal")
W("type/momentum/release", f"execute if score {CUR} zy.tier matches 4.. if score {CUR} zy.pr3 matches 1 run function zy:type/momentum/sling",
  f"execute unless score {CUR} zy.tier matches 4.. run effect give @s minecraft:levitation 1 6 true",
  "execute if score @s zy.ten matches 2 run effect give @s minecraft:levitation 1 9 true",
  "function zy:fx/scan/momentum", dust("momentum"), "particle minecraft:gust ~ ~0.5 ~ 0.3 0.2 0.3 0 3 normal",
  "particle minecraft:cloud ~ ~0.2 ~ 0.4 0.1 0.4 0.2 20 normal", "playsound minecraft:entity.breeze.wind_burst player @a ~ ~ ~ 1 1.2")
W("type/alteration/burst", f"execute if score {CUR} zy.tier matches 7.. if score {CUR} zy.pr4 matches 1 run function zy:type/alteration/release",
  # below tier 7, or with nothing to share, the seal leaves its own toxin
  *foes(4, "effect give @s minecraft:poison 5 0 true", "effect give @s minecraft:weakness 5 0 true"),
  "execute if score @s zy.ten matches 2 as @e[distance=..4,%s,tag=zy.foe] run effect give @s minecraft:wither 4 1 true" % NEAR,
  "function zy:fx/scan/alteration", dust("alteration", 60, "2 0.5 2"), "particle minecraft:witch ~ ~1 ~ 1.5 0.4 1.5 0.1 40 normal",
  "playsound minecraft:entity.splash_potion.break player @a ~ ~ ~ 1 0.8")
s = rd("type/perception/release")
f = ("execute if score @s zy.ten matches 1.. as @e[distance=..8,%s] run function zy:util/foe\n" % NEAR +
     "execute if score @s zy.ten matches 1.. as @e[distance=..8,%s,tag=zy.foe] run effect give @s minecraft:glowing 8 0 true\n" % NEAR +
     "function zy:fx/scan/reveal\nparticle minecraft:sculk_charge_pop ~ ~1.2 ~ 0.4 0.5 0.4 0.05 24 normal\n"
     "playsound minecraft:block.sculk_sensor.clicking player @a ~ ~ ~ 1.5 1.4\n")
if f not in s: s = s.rstrip("\n") + "\n" + f
wr("type/perception/release", s)
W("type/essence/release", "scoreboard players set #k zy.tmp 20", "scoreboard players operation #k zy.tmp *= #tn zy.tmp",
  f"scoreboard players operation {CUR} zy.esskeep = #k zy.tmp", "function zy:fx/scan/essence", dust("essence"),
  "particle minecraft:wax_on ~ ~1 ~ 0.4 0.7 0.4 2 24 normal",
  f"execute at {CUR} run particle minecraft:totem_of_undying ~ ~1 ~ 0.4 0.6 0.4 0.25 24 normal",
  "playsound minecraft:block.beacon.power_select player @a ~ ~ ~ 0.8 1.6")
# Anchor: the place the bearer leaves collapses
s = rd("type/anchor/release")
f = ("function zy:fx/scan/anchor\n" + "\n".join(foes(4, "effect give @s minecraft:slowness 3 3 true")) + "\n" + dust("anchor", 50, "1 0.6 1") + "\n")
a = f"scoreboard players add {CUR} zy.cost 30\n"
if f not in s: assert a in s; s = s.replace(a, a + f, 1)
wr("type/anchor/release", s)
s = rd("seal/release"); head = s[:s.index("execute if entity @s[tag=zy.s1]")] if "#tn" not in s else s[:s.index("scoreboard players set #tn")]
tail = s[s.index("playsound zy:seal.dissolve"):]
wr("seal/release", head + "\n".join([
  "scoreboard players set #tn zy.tmp 10", "execute if score @s zy.ten matches 1 run scoreboard players set #tn zy.tmp 15",
  "execute if score @s zy.ten matches 2 run scoreboard players set #tn zy.tmp 20",
  "execute if entity @s[tag=zy.s0] run function zy:type/siphon/release", "execute if entity @s[tag=zy.s1] run function zy:type/life/release",
  "execute if entity @s[tag=zy.s2] run function zy:type/relay/release", "execute if entity @s[tag=zy.s3] run function zy:type/momentum/release",
  "execute if entity @s[tag=zy.s4] run function zy:type/alteration/burst", "execute if entity @s[tag=zy.s5] run function zy:type/perception/release",
  "execute if entity @s[tag=zy.s8] run function zy:type/perception/release", "execute if entity @s[tag=zy.s6] run function zy:type/essence/release",
  "execute if entity @s[tag=zy.s7] run function zy:type/anchor/release"]) + "\n" + tail)

# ------------------------------------------------------------------ 5. padlocks, Resonance
for n in range(2, 8):
    for k in "gt": after(f"prog/print/{k}{n}", "function zy:prog/count", "function zy:hud/state")
W("prog/res_intro", "scoreboard players set @s zy.rtu 1",
  'tellraw @s ["", {"text": "◈ ", "color": "#a569f0"}, {"translate": "zy.res.intro", "fallback": "Something wakes in your network: Resonance, its memory. Every link that serves, every place you discover feeds it (right arc). When the arc is full, the network grows.", "color": "gray"}]',
  "playsound zy:net.hum player @s ~ ~ ~ 0.7 1.6")
after("prog/second", "function zy:prog/detect", "execute unless score @s zy.rtu matches 1 if score @s zy.res matches 1.. run function zy:prog/res_intro")
WHAT = {"en_us": "§d§lRESONANCE\n§fWhat it is §8→ §7the memory of your network (right arc)\n§fFed by §8→ §7Siphon, wounds shared with allies, places discovered, events, contracts\n§fOpens §8→ §7tiers: seals, range, points\n§fStuck §8→ §7the world holds the next step",
        "fr_fr": "§d§lRÉSONANCE\n§fC'est §8→ §7la mémoire de ton réseau (arc de droite)\n§fNourrie par §8→ §7Siphon, blessures partagées des alliés, lieux découverts, événements, contrats\n§fElle ouvre §8→ §7les paliers : sceaux, portée, points\n§fBloquée §8→ §7le monde garde la suite"}
INTRO = {"en_us": "Something wakes in your network: Resonance, its memory. Every link that serves, every place you discover feeds it (right arc). When the arc is full, the network grows.",
         "fr_fr": "Quelque chose s'éveille dans ton réseau : la Résonance, sa mémoire. Chaque lien utile, chaque lieu découvert la nourrit (arc de droite). Quand l'arc est plein, le réseau grandit."}
SH = {"en_us": "§b§lCONTROLS · EFFECTS\n§fHold 0.5 s, aim §8→ §7shatters the bearer in sight (96 m)\n§f§5Siphon §8→ §7takes back a last gulp\n§f§cLife §8→ §7stored wounds\n§f§6Relay §8→ §7discharge, links renewed\n§f§9Momentum §8→ §7lifted, then slingshot (T4)\n§f§aAlteration §8→ §7toxic cloud\n§f§fPerception §8→ §7exposed + blinded\n§f§eTransfusion §8→ §7kept 10 s\n§f§dAnchor §8→ §7recall / swap\n§8A stretched link breaks harder.",
      "fr_fr": "§b§lCOMMANDE · EFFETS\n§fMaintien 0,5 s, vise §8→ §7brise le porteur visé (96 m)\n§f§5Siphon §8→ §7reprend une dernière gorgée\n§f§cVie §8→ §7blessures stockées\n§f§6Relais §8→ §7décharge, liens ravivés\n§f§9Élan §8→ §7soulevé, puis fronde (P4)\n§f§aAltération §8→ §7nuage toxique\n§f§fPerception §8→ §7exposé + aveuglé\n§f§eTransfusion §8→ §7gardée 10 s\n§f§dAncre §8→ §7rappel / échange\n§8Un lien tendu se brise plus fort."}
REP = [("§78 → 24 bl", "§716 → 64 bl"), ("8 → 24 bl", "16 → 64 bl"), ("+4 blocks of network range", "+8 blocks of network range"), ("+4 blocs de portée réseau", "+8 blocs de portée réseau"),
       ("being within 6 blocks seals", "being within 10 blocks seals"), ("un être à 6 blocs ou moins", "un être à 10 blocs ou moins"), ("up to 48 m;", "up to 96 m;"), ("jusqu'à 48 m ;", "jusqu'à 96 m ;")]
for w in ("blocks", "blocs"): # longest first, so that a value just written is never replaced again
    for a, b, n in ((12, 24, "4 pa"), (10, 18, "3 pa"), (8, 14, "3 pa"), (6, 10, "2 pa")):
        for pk in ("packets", "paquets"): REP.append((f"{n[0]} {pk} · {a} {w}", f"{n[0]} {pk} · {b} {w}"))
for lg in ("en_us", "fr_fr"):
    p = os.path.join(LANG, lg + ".json"); o = jl(p)
    for k, v in o.items():
        for a, b in REP: v = v.replace(a, b)
        o[k] = v
    o["zy.badge.shatter.fx"] = SH[lg]; o["zy.badge.res.what"] = WHAT[lg]; o["zy.res.intro"] = INTRO[lg]; jd(p, o)
for d, _, fs in os.walk(D):
    for f in fs:
        if not f.endswith((".json", ".mcfunction")): continue
        p = os.path.join(d, f); s = o = open(p, encoding="utf-8").read()
        for a, b in REP: s = s.replace(a, b)
        if s != o: open(p, "w", encoding="utf-8", newline="\n").write(s)
p = os.path.join(D, "powers", "shatter.json"); o = jl(p); o["badges"][0]["text"]["fallback"] = SH["en_us"]; jd(p, o)
p = os.path.join(D, "powers", "lore", "resonance.json"); o = jl(p)
o["badges"] = [b for b in o["badges"] if b["text"].get("translate") != "zy.badge.res.what"]
o["badges"].insert(0, {"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/info.png", "fallback": "origins:textures/gui/badge/isaacfanta/info.png",
                       "text": {"translate": "zy.badge.res.what", "fallback": WHAT["en_us"]}}); jd(p, o)

# ------------------------------------------------------------------ 6. large modpacks
# A player's NBT carries the recipe book (900 KB in a large pack): read Pos on a marker, food and health by criterion.
s = rd("load")
for c, o, k in (("points de faim du joueur, tenus à jour par le jeu (évite de lire son NBT).", "zy.fdc", "food"),
                ("cœurs du joueur en PV entiers, tenus à jour par le jeu (évite de lire son NBT).", "zy.vit", "health"),
                ("dernière valeur de zy.vit déjà traitée par le sceau de Vie.", "zy.vik", "dummy"),
                ("sur un joueur scellé : ZyoN dont il a déjà vu le message de pacte.", "zy.pkm", "dummy"),
                ("1 quand la touche de la Vue du réseau a été présentée au joueur.", "zy.rtk", "dummy")):
    if f"objectives add {o} " not in s: s = s.rstrip("\n") + f"\n# {o} : {c}\nscoreboard objectives add {o} {k}\n"
wr("load", s)
W("util/pos", "data modify storage zy:m pos set from entity @s Pos", "kill @s")
W("util/food", "execute if score @s zy.fdc matches 0.. run return run scoreboard players operation @s zy.food = @s zy.fdc",
  "execute store result score @s zy.food run data get entity @s foodLevel")
for p in ("core/pulse_logic", "core/second", "hud/state"):
    sub(p, "execute store result score @s zy.food run data get entity @s foodLevel", "function zy:util/food")
MK = "summon minecraft:marker run function zy:util/pos"
sub("multi/react/tp", "data modify storage zy:m tp set from entity @s Pos", "execute at @s " + MK)
s = rd("multi/react/tp").replace("storage zy:m tp[", "storage zy:m pos["); wr("multi/react/tp", s)
sub("ring/seat", "execute on vehicle store result score #vy zy.tmp run data get entity @s Pos[1] 100",
    "execute on vehicle at @s " + MK + "\nexecute store result score #vy zy.tmp run data get storage zy:m pos[1] 100")
for p, x, z in (("prog/pearl_check", "#dx", "#dz"), ("prog/pearl_start", "@s zy.epx", "@s zy.epz")):
    a = x if " " in x else x + " zy.tmp"; b = z if " " in z else z + " zy.tmp"
    sub(p, f"execute store result score {a} run data get entity @s Pos[0]\nexecute store result score {b} run data get entity @s Pos[2]",
        f"execute at @s {MK}\nexecute store result score {a} run data get storage zy:m pos[0]\nexecute store result score {b} run data get storage zy:m pos[2]")
# Life: a player's health is read again only when its whole value moved
L = "execute store result score #h zy.tmp run data get entity @s Health 10"
sub("type/life/read", L, "execute if entity @s[type=player] if score @s zy.vik = @s zy.vit run return run scoreboard players set @s zy.dmg 0\n"
    "execute if entity @s[type=player] run scoreboard players operation @s zy.vik = @s zy.vit\n" + L)
def pred(n, **k): jd(os.path.join(D, "predicate", n + ".json"), {"condition": "minecraft:entity_properties", "entity": "this", "predicate": k})
pred("airborne", flags={"is_on_ground": False}); pred("flying", flags={"is_flying": True})
for n in ("fire_resistance", "dolphins_grace", "hero_of_the_village"): pred("fx_" + n, effects={"minecraft:" + n: {}})
sub("core/half", "if entity @s[nbt={OnGround:0b}]", "if predicate zy:airborne")
# is_flying is also true in creative flight: it only spares the NBT read, the exact test stays behind it
sub("core/half", "store result score @s zy.gld if entity @s[nbt={FallFlying:1b}]", "if predicate zy:flying store result score @s zy.gld if entity @s[nbt={FallFlying:1b}]")
sub("multi/react/tp_cmp", "matches 16.. if entity @s[nbt={FallFlying:1b}]", "matches 16.. if predicate zy:flying")
sub("multi/react/second", "tag @a[tag=zy.owned,nbt={FallFlying:1b}] add zy.glide", "execute as @a[tag=zy.owned] if predicate zy:flying if entity @s[nbt={FallFlying:1b}] run tag @s add zy.glide")
sub("multi/react/second", 'if data entity @s active_effects[{id:"minecraft:fire_resistance"}]', "if predicate zy:fx_fire_resistance")
for n in ("dolphins_grace", "hero_of_the_village"): sub("prog/detect", f'if data entity @s active_effects[{{id:"minecraft:{n}"}}]', f"if predicate zy:fx_{n}")
G = "execute if score @s zy.pr4 matches 0 if score @s zy.pt4 matches 0..1 store result score "
sub("prog/detect", "execute store result score #ef zy.tmp run data get entity @s active_effects", "scoreboard players set #ef zy.tmp 0\n" + G + "#ef zy.tmp run data get entity @s active_effects")
sub("prog/detect", "execute store result score #eh zy.tmp if data", G + "#eh zy.tmp if data")
# a starving network hurts, it does not kill: nothing below 2 hearts
sub("core/critical", "execute if score #c zy.tmp matches 0 run damage @s 1 zy:backlash", "execute if score #c zy.tmp matches 0 unless score @s zy.vit matches ..4 run damage @s 1 zy:backlash")
for a, n in (("unless", 2), ("if", 1)):
    sub("network/backlash", f"execute {a} score {CUR} zy.a3 matches 1 run damage", f"execute unless score {CUR} zy.vit matches ..4 {a} score {CUR} zy.a3 matches 1 run damage")
# a server with PvP off refuses damage « by » a player on a player: the share was healed on one side and never paid on the other
s = rd("type/life/hit"); l = "$execute if entity @s[type=player] run return run damage @s $(s) zy:link\n"
if l not in s: wr("type/life/hit", s.replace("$damage @s $(s) zy:link by", l + "$damage @s $(s) zy:link by", 1))
assert l in rd("type/life/hit")
# modded monsters: same judgement everywhere (cached on the mob for the repeated checks)
W("util/foe_once", "execute if entity @s[tag=zy.fok] run return 0", "tag @s add zy.fok", "function zy:util/foe")
h = jl(os.path.join(T, "hostile.json"))
for t in ("warden", "wither", "ravager", "hoglin", "zoglin", "elder_guardian", "giant"):
    if "minecraft:" + t not in h["values"]: h["values"].insert(0, "minecraft:" + t)
jd(os.path.join(T, "hostile.json"), h)
sub("core/signature", "execute as @e[type=#zy:hostile,distance=..24,sort=random,limit=1] run", "execute as @e[type=!#zy:inert,type=!player,distance=..24] run function zy:util/foe_once\n"
    "execute as @e[type=!#zy:inert,type=!player,tag=zy.foe,distance=..24,sort=random,limit=1] run")
s = rd("type/momentum/drift")
if "foe_once" not in s:
    i = s.index(f"execute if score @s zy.mm matches 2 if score {CUR} zy.a16 matches 1 run effect")
    s = s[:i] + f"execute if score @s zy.mm matches 2 if score {CUR} zy.a16 matches 1 as @e[type=!#zy:inert,type=!player,tag=!zy.m,distance=..4] run function zy:util/foe_once\n" + s[i:]
    wr("type/momentum/drift", s.replace("@e[type=#zy:hostile,tag=!zy.m,", "@e[type=!#zy:inert,type=!player,tag=zy.foe,tag=!zy.m,"))
sub("type/life/spread", "@s[type=!#zy:hostile,tag=!zy.foe,tag=!zy.cur]", "@s[tag=!zy.foe,tag=!zy.cur]")
# bearers sealed before this version are judged once
s = rd("seal/chan")
if "util/foe" not in s: wr("seal/chan", s.rstrip("\n") + "\nfunction zy:util/foe\n")
wr("seal/new", rd("seal/new").replace("zy.ten 0\nfunction zy:util/foe\n", "zy.ten 0\n"))
# pact: the chat line once per network, again after a broken pact
after("pact/sealed_msg", "scoreboard players enable @s zy.ok", "execute if score @s zy.pkm = #o zy.tmp run return 0\nscoreboard players operation @s zy.pkm = #o zy.tmp")
after("pact/revoke", "scoreboard players reset @s zy.trust", "scoreboard players reset @s zy.pkm")
# third key: Origins leaves it unbound by default, the chat shows the player's real binding
KEY = {"en_us": ["Link View and quick swap use this key: ", ". If it is not bound, set \"Ternary active\" in Options > Controls."],
       "fr_fr": ["La Vue du réseau et l'échange rapide utilisent cette touche : ", ". Si elle n'est pas attribuée, règle le 3e pouvoir actif d'Origins dans Options > Commandes."]}
W("prog/key_intro", "scoreboard players set @s zy.rtk 1", 'tellraw @s ["", {"text": "◈ ", "color": "#a569f0"}, {"translate": "zy.key.intro.a", "fallback": "%s", "color": "gray"}, '
  '{"keybind": "key.origins.ternary_active", "color": "aqua"}, {"translate": "zy.key.intro.b", "fallback": %s, "color": "gray"}]' % (KEY["en_us"][0], json.dumps(KEY["en_us"][1])))
after("prog/second", "function zy:prog/detect", "execute unless score @s zy.rtk matches 1 run function zy:prog/key_intro")
for lg in KEY:
    p = os.path.join(LANG, lg + ".json"); o = jl(p); o["zy.key.intro.a"], o["zy.key.intro.b"] = KEY[lg]; jd(p, o)
print("zy_links: ok")
