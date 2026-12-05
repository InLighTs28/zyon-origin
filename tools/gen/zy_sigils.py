# ZyoN — seal fixes (run AFTER zy_events.py, then zy_plate.py; re-runnable):
#  * Momentum pulls / pushes smoothly, without hitting: mobs get a velocity nudge every half second (Motion),
#    player bearers through the power zy:momentum_drift (Apoli add_velocity). No damage, no hurt animation, no aggro.
#  * Anchor can be put on yourself: shattering your own Anchor swaps you with your nearest other Anchor bearer.
#  * Momentum slingshot was triggered twice on shatter.
import json, os
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
LANG = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy", "lang")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
CUR = "@a[tag=zy.cur,limit=1]"

# ------------------------------------------------------------------ Momentum: smooth pull / push, strength = OUT (zy.o3), mode per bearer (zy.mm)
W("type/momentum/drift.mcfunction", [
    "# as a Momentum bearer with OUT > 0, every half second. Mode (per bearer, emitter OPTION): 0 pull beyond 4 m, 1 push under 7 m,",
    "# 2 leash: pulled beyond 6 m, pushed under 3 m (escort a villager, keep a mob at bay)",
    "scoreboard players set #dir zy.tmp 0",
    f"execute if score @s zy.mm matches 0 unless entity {CUR[:-1]},distance=..4] run scoreboard players set #dir zy.tmp 1",
    f"execute if score @s zy.mm matches 1 if entity {CUR[:-1]},distance=..7] run scoreboard players set #dir zy.tmp -1",
    f"execute if score @s zy.mm matches 2 unless entity {CUR[:-1]},distance=..6] run scoreboard players set #dir zy.tmp 1",
    f"execute if score @s zy.mm matches 2 if entity {CUR[:-1]},distance=..3] run scoreboard players set #dir zy.tmp -1",
    "execute unless score #dir zy.tmp matches 0 run function zy:type/momentum/pull"])
W("type/momentum/pull.mcfunction", [
    "# nudge toward the ZyoN (#dir 1) or away (#dir -1), strength = OUT (1-4 = 25-100 %). No damage, no hurt animation, no aggro.",
    "execute if entity @s[type=player] if score #dir zy.tmp matches 1 run function zy:type/momentum/tag_pull",
    "execute if entity @s[type=player] if score #dir zy.tmp matches -1 run function zy:type/momentum/tag_push",
    "particle dust{color:[0.25,0.61,1.00],scale:0.9} ~ ~1 ~ 0.3 0.5 0.3 0 5 force",
    "execute if entity @s[type=player] run return 0",
    f"execute facing entity {CUR} feet run summon minecraft:marker ^ ^ ^1 {{Tags:[\"zy.vec\"]}}",
    "execute store result score #x0 zy.tmp run data get entity @s Pos[0] 1000",
    "execute store result score #z0 zy.tmp run data get entity @s Pos[2] 1000",
    "execute store result score #x1 zy.tmp run data get entity @e[type=marker,tag=zy.vec,limit=1] Pos[0] 1000",
    "execute store result score #z1 zy.tmp run data get entity @e[type=marker,tag=zy.vec,limit=1] Pos[2] 1000",
    "kill @e[type=marker,tag=zy.vec]",
    "scoreboard players operation #x1 zy.tmp -= #x0 zy.tmp", "scoreboard players operation #z1 zy.tmp -= #z0 zy.tmp",
    "scoreboard players operation #x1 zy.tmp *= #dir zy.tmp", "scoreboard players operation #z1 zy.tmp *= #dir zy.tmp",
    "scoreboard players operation #x1 zy.tmp *= @s zy.o3", "scoreboard players operation #z1 zy.tmp *= @s zy.o3",
    "# OUT 4 = about 0.35 block/tick, gone in a few ticks with ground friction: a steady drift of ~1.5 blocks per second",
    "execute store result entity @s Motion[0] double 0.0000875 run scoreboard players get #x1 zy.tmp",
    "execute store result entity @s Motion[2] double 0.0000875 run scoreboard players get #z1 zy.tmp"])
for nm, t_ in (("pull", "mp"), ("push", "mq")):
    W(f"type/momentum/tag_{nm}.mcfunction", [f"execute if score @s zy.o3 matches {i} run tag @s add zy.{t_}{i}" for i in range(1, 5)])
h = rd("core/half.mcfunction").split(chr(10))
h = [l for l in h if not l.startswith("tag @e[tag=zy.owned,tag=zy.m") and "type/momentum/pull" not in l and "type/momentum/drift" not in l and "minecraft:levitation" not in l]
CLR = ["tag @e[tag=zy.owned,tag=zy.mpull] remove zy.mpull", "tag @e[tag=zy.owned,tag=zy.mpush] remove zy.mpush"] +       [f"tag @e[tag=zy.owned,tag=zy.{t_}{i}] remove zy.{t_}{i}" for t_ in ("mp", "mq") for i in range(1, 5)]
MOM = ["execute as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.o3=1..}] at @s run function zy:type/momentum/drift",
       "execute if score @s zy.tier matches 6.. if predicate zy:sneaking if entity @s[nbt={OnGround:0b}] run effect give @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.o3=1..}] minecraft:levitation 1 1 true"]
wr("core/half.mcfunction", chr(10).join(CLR + MOM + [l for l in h if l]) + chr(10))
acts = []
for t_, sign in (("mp", -1), ("mq", 1)):
    for i in range(1, 5):
        acts.append({"type": "apoli:selector_action", "selector": f"@a[tag=zy.{t_}{i},distance=..48]",
                     "bientity_action": {"type": "apoli:add_velocity", "reference": "position", "x": 0, "y": 0.01 * i, "z": round(sign * 0.0875 * i, 4)}})
jd(os.path.join(P, "momentum_drift.json"), {"type": "apoli:action_over_time", "hidden": True, "interval": 10,
                                             "entity_action": {"type": "apoli:and", "actions": acts}})
op = os.path.join(D, "origins", "zyon.json"); o = jl(op)
if "zy:momentum_drift" not in o["powers"]: o["powers"].insert(o["powers"].index("zy:sling") + 1 if "zy:sling" in o["powers"] else len(o["powers"]), "zy:momentum_drift")
jd(op, o)
s = rd("seal/release.mcfunction"); SL = "execute if entity @s[tag=zy.s3] if score @a[tag=zy.cur,limit=1] zy.tier matches 4.. run function zy:type/momentum/sling\n"
while s.count(SL) > 1: s = s.replace(SL + SL, SL)
wr("seal/release.mcfunction", s)

# ------------------------------------------------------------------ Anchor on yourself
s = rd("seal/place_check.mcfunction")
s = s.replace("unless score @s zy.sel matches 5 run return run function zy:msg/not_self",
              "unless score @s zy.sel matches 5 unless score @s zy.sel matches 7 run return run function zy:msg/not_self")
wr("seal/place_check.mcfunction", s)
r = rd("type/anchor/release.mcfunction")
SELF = "execute if entity @s[tag=zy.cur] run return run function zy:type/anchor/self"
if SELF not in r: wr("type/anchor/release.mcfunction", SELF + "\n" + r)
W("type/anchor/self.mcfunction", [
    "# your own Anchor shattered: swap places with your nearest other Anchor bearer",
    "tag @e[tag=zy.mine,tag=zy.s7,tag=!zy.cur,sort=nearest,limit=1] add zy.ancB",
    "execute unless entity @e[tag=zy.ancB,limit=1] run return run function zy:msg/anchor_none",
    "advancement grant @s only zy:zyon/anchor",
    "scoreboard players add @s zy.cost 30",
    "particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.6 0.4 0.05 40 force",
    "execute at @e[tag=zy.ancB,limit=1] run particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.6 0.4 0.05 40 force",
    "function zy:type/anchor/swap",
    "playsound zy:net.warp player @a ~ ~ ~ 1 0.6",
    "tag @e[tag=zy.ancB] remove zy.ancB"])

# message: no other Anchor
tp = os.path.join(P, "hud", "text.json"); tj = jl(tp)
bar = [x for x in tj["entity_action"]["actions"] if x.get("bar") == "top_center"][0]["text"]
def note_of(e):
    for c in e.get("condition", {}).get("conditions", []):
        if c.get("objective") == "zy.note" and c.get("comparison") == "==": return c["compare_to"]
tmpl = {note_of(e): e for e in bar}
bar[:] = [e for e in bar if note_of(e) != 83]
L("zy.hud.note.anchor_none", "NO OTHER ANCHOR ▸ NOTHING TO SWAP", "AUCUNE AUTRE ANCRE ▸ RIEN À ÉCHANGER")
e = json.loads(json.dumps(tmpl[69]))
m = [x for x in e["text"]["extra"] if isinstance(x, dict) and "translate" in x][0]
m["translate"] = "zy.hud.note.anchor_none"; m["fallback"] = EN["zy.hud.note.anchor_none"]
for c in e["condition"]["conditions"]:
    if c.get("objective") == "zy.note": c["compare_to"] = 83
bar.append(e); jd(tp, tj)
W("msg/anchor_none.mcfunction", [f"scoreboard players set {CUR} zy.note 83", f"scoreboard players set {CUR} zy.msg 40",
                                  f"execute as {CUR} at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.6 0.6"])

# ------------------------------------------------------------------ texts
L("zy.badge.place.self", "§b▸ INPUT §8│ §7Sneak + tap: seal yourself (Life, Alteration, Erase and Anchor only).",
  "§b▸ COMMANDE §8│ §7Accroupi + appui : te sceller toi-même (Vie, Altération, Effacer et Ancre uniquement).")
L("zy.badge.seal.anchor", "§d▸ Anchor, tier 6 §8│ §7shatter it to recall the bearer to you. Tier 7: swaps two anchored beings. On yourself: shatter it to swap places with your nearest other Anchor bearer.",
  "§d▸ Ancre, palier 6 §8│ §7brise-la pour rappeler le porteur à toi. Palier 7 : échange deux êtres ancrés. Sur toi : brise-la pour échanger ta place avec ton autre porteur d'Ancre le plus proche.")
L("zy.badge.seal.momentum", "§9▸ Momentum, tier 2 §8│ §7bearers drift toward you, without being hit. Tier 4: slingshot on shatter. Tier 6: sneak mid-air to lift them.",
  "§9▸ Élan, palier 2 §8│ §7les porteurs glissent vers toi, sans être frappés. Palier 4 : fronde en brisant. Palier 6 : accroupi en l'air, tu les soulèves.")

for fn, src in (("en_us.json", EN), ("fr_fr.json", FR)):
    p = os.path.join(LANG, fn); d_ = jl(p); d_.update(src); jd(p, d_)
def sync(o):
    if isinstance(o, dict):
        if "translate" in o and o["translate"] in EN and "fallback" in o: o["fallback"] = EN[o["translate"]]
        for v in o.values(): sync(v)
    elif isinstance(o, list):
        for v in o: sync(v)
for root, _, files in os.walk(D):
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f); o_ = jl(p); before = json.dumps(o_); sync(o_)
            if json.dumps(o_) != before: jd(p, o_)
print("sigils applied")
