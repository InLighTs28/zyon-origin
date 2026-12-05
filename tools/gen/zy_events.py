# ZyoN — network events & hostile signature pacing (run AFTER zy_tuner.py, then zy_plate.py; re-runnable):
#  * Hostile signature: random 90-150 s (Jammer augment 240-360 s) instead of every 10 s.
#  * Network events: about one every 1-2 Minecraft days of active network at first (1200-2400 s), down to
#    0.5-1 day at tier 6+. The first one no longer comes 2 min after picking the origin.
#  * New events unlocked by tier (the pool grows as the ZyoN levels up):
#      T0  Signal Spike (gold, touch it with a sealing hand)              existing
#      T1  Drift (violet): stay within 6 blocks of the node for 5 s        -> seal fully regenerated, +Resonance
#      T3  Omega Intrusion (red, touch it)                                 existing
#      T4  Echo (cyan): hit the node with an Emitter packet                -> packets refilled, +Flux +Resonance
#      T6  Cascade (pink): two nodes at once, touch both within 15 s       -> every seal regenerated, big bonus
import json, os
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
LANG = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy", "lang")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
def ensure_after(p, after, line):
    s = rd(p)
    if line in s: return
    assert after in s, (p, after); wr(p, s.replace(after, after + "\n" + line, 1))
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
CUR = "@a[tag=zy.cur,limit=1]"

# ------------------------------------------------------------------ objective
ensure_after("load.mcfunction", "scoreboard objectives add zy.evt dummy", "scoreboard objectives add zy.evp dummy")

# ------------------------------------------------------------------ hostile signature: much rarer
s = rd("core/signature.mcfunction").split("\n")
s = [l for l in s if l and "zy.sigt" not in l]
W("core/signature.mcfunction", ["# a hostile within 24 blocks locks onto the network: next lock in 90-150 s (Jammer 240-360 s)",
    "execute store result score @s zy.sigt run random value 90..150",
    "execute if score @s zy.a2 matches 1 store result score @s zy.sigt run random value 240..360"] + [l for l in s if not l.startswith("#")])
for f in ("origin/fresh.mcfunction", "core/death.mcfunction"):
    if os.path.exists(os.path.join(F, f)):
        t = rd(f)
        t = t.replace("scoreboard players set @s zy.evcd 120", "execute store result score @s zy.evcd run random value 1200..2400")
        if "zy.sigt" not in t: t += "execute store result score @s zy.sigt run random value 90..150\n"
        wr(f, t)

# ------------------------------------------------------------------ scheduler
SEL = "tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0}"
W("ev/start.mcfunction", [
    "# next event: 1-2 Minecraft days of active network at first, 0.5-1 day at tier 6+",
    "execute store result score @s zy.evcd run random value 1200..2400",
    "execute if score @s zy.tier matches 2..3 store result score @s zy.evcd run random value 1000..2000",
    "execute if score @s zy.tier matches 4..5 store result score @s zy.evcd run random value 800..1700",
    "execute if score @s zy.tier matches 6.. store result score @s zy.evcd run random value 600..1200",
    f"tag @e[{SEL},sort=random,limit=1] add zy.evnew",
    "execute unless entity @e[tag=zy.evnew,limit=1] run return 0",
    "# pool grows with the tier: 1 spike, 2 drift (T1), 3 intrusion (T3), 4 echo (T4), 5 cascade (T6)",
    "execute store result score #r zy.tmp run random value 1..100",
    "scoreboard players set #k zy.tmp 1",
    "execute if score @s zy.tier matches 1..2 if score #r zy.tmp matches 61.. run scoreboard players set #k zy.tmp 2",
    "execute if score @s zy.tier matches 3 if score #r zy.tmp matches 41..70 run scoreboard players set #k zy.tmp 2",
    "execute if score @s zy.tier matches 3 if score #r zy.tmp matches 71.. run scoreboard players set #k zy.tmp 3",
    "execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 26..45 run scoreboard players set #k zy.tmp 2",
    "execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 46..70 run scoreboard players set #k zy.tmp 3",
    "execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 71.. run scoreboard players set #k zy.tmp 4",
    "execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 21..35 run scoreboard players set #k zy.tmp 2",
    "execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 36..55 run scoreboard players set #k zy.tmp 3",
    "execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 56..75 run scoreboard players set #k zy.tmp 4",
    "execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 76.. run scoreboard players set #k zy.tmp 5",
    "# Echo needs an Emitter, Cascade a second free bearer",
    "execute if score #k zy.tmp matches 4 if score @s zy.etier matches 0 if score @s zy.mtier matches 0 run scoreboard players set #k zy.tmp 1",
    f"execute if score #k zy.tmp matches 5 unless entity @e[{SEL},tag=!zy.evnew,limit=1] run scoreboard players set #k zy.tmp 3",
    "execute if score #k zy.tmp matches 1 as @e[tag=zy.evnew] run function zy:ev/spike_begin",
    "execute if score #k zy.tmp matches 2 as @e[tag=zy.evnew] run function zy:ev/drift_begin",
    "execute if score #k zy.tmp matches 3 as @e[tag=zy.evnew] run function zy:ev/intr_begin",
    "execute if score #k zy.tmp matches 4 as @e[tag=zy.evnew] run function zy:ev/echo_begin",
    "execute if score #k zy.tmp matches 5 as @e[tag=zy.evnew] run function zy:ev/casc_begin",
    f"execute if score #k zy.tmp matches 5 as @e[{SEL},tag=!zy.evnew,sort=random,limit=1] run function zy:ev/casc_begin",
    "execute if score #k zy.tmp matches 5 run function zy:msg/ev_casc",
    "tag @e[tag=zy.evnew] remove zy.evnew"])

# ------------------------------------------------------------------ begin / resolve
def begin(tag, mode, secs, msg=None):
    return [f"tag @s add {tag}", f"scoreboard players set @s zy.evt {secs}", "scoreboard players set @s zy.evp 0",
            f"scoreboard players set #mode zy.tmp {mode}", "function zy:ring/recolor"] + ([f"function zy:msg/{msg}"] if msg else [])
W("ev/drift_begin.mcfunction", begin("zy.evdrift", 5, 10, "ev_drift"))
W("ev/echo_begin.mcfunction", begin("zy.evecho", 6, 10, "ev_echo"))
W("ev/casc_begin.mcfunction", begin("zy.evcasc", 7, 15))
clear = [l for l in rd("ev/clear.mcfunction").split("\n") if l and not l.startswith("tag @s remove zy.ev")]
W("ev/clear.mcfunction", ["tag @s remove zy.evspike", "tag @s remove zy.evintr", "tag @s remove zy.evdrift",
                          "tag @s remove zy.evecho", "tag @s remove zy.evcasc"] + clear)
# drift (as the bearer): stay close
W("ev/drift_ok.mcfunction", ["function zy:ev/clear", "scoreboard players set @s zy.integ 120",
    f"scoreboard players add {CUR} zy.res 150", f"scoreboard players add {CUR} zy.sync 15",
    "particle minecraft:dust{color:[0.6,0.4,1.0],scale:1.2} ~ ~1 ~ 0.4 0.8 0.4 0 30 force", "function zy:msg/drift_ok"])
W("ev/drift_fail.mcfunction", ["function zy:ev/clear", "scoreboard players remove @s zy.integ 30",
    "execute if score @s zy.integ matches ..4 run scoreboard players set @s zy.integ 5",
    "particle minecraft:smoke ~ ~1 ~ 0.3 0.6 0.3 0.02 20 force", "function zy:msg/drift_fail"])
# echo (as the player, from seal/touch through a packet)
W("ev/echo_ok.mcfunction", ["scoreboard players set #evdone zy.tmp 1",
    "execute as @e[tag=zy.tgt,limit=1] run function zy:ev/clear",
    "scoreboard players set @s zy.epk 9", "scoreboard players add @s zy.res 250", "scoreboard players add @s zy.gain 40",
    "scoreboard players add @s zy.sync 25",
    "execute as @e[tag=zy.tgt,limit=1] at @s run particle minecraft:end_rod ~ ~1 ~ 0.4 0.8 0.4 0.15 40 force",
    "function zy:msg/echo_ok"])
W("ev/echo_miss.mcfunction", ["function zy:ev/clear", "function zy:msg/echo_miss"])
# cascade: each touch clears one node; all cleared = success
W("ev/casc_hit.mcfunction", ["scoreboard players set #evdone zy.tmp 1",
    "execute as @e[tag=zy.tgt,limit=1] run function zy:ev/clear",
    "execute as @e[tag=zy.tgt,limit=1] at @s run particle minecraft:dust{color:[1.0,0.35,0.9],scale:1.2} ~ ~1 ~ 0.4 0.8 0.4 0 30 force",
    "playsound zy:ui.select player @s ~ ~ ~ 0.6 1.3",
    "execute unless entity @e[tag=zy.owned,tag=zy.evcasc,limit=1] run function zy:ev/casc_ok"])
W("ev/casc_ok.mcfunction", ["scoreboard players add @s zy.res 500", "scoreboard players add @s zy.gain 60",
    "scoreboard players add @s zy.sync 40", "scoreboard players set @e[tag=zy.mine] zy.integ 120", "function zy:msg/casc_ok"])
W("ev/casc_fail.mcfunction", ["execute as @e[tag=zy.owned,tag=zy.evcasc] run function zy:ev/clear",
    f"scoreboard players remove {CUR} zy.sync 15", "function zy:network/backlash", "function zy:msg/casc_fail"])

# per-second tick (as the bearer): visuals, drift progress, timeouts
tk = [l for l in rd("ev/tick.mcfunction").split("\n") if l and not any(x in l for x in ("zy.evdrift", "zy.evecho", "zy.evcasc"))]
tk += ["execute if entity @s[tag=zy.evdrift] run particle minecraft:dust{color:[0.6,0.4,1.0],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force " + CUR,
       f"execute if entity @s[tag=zy.evdrift] if entity {CUR.replace(']', ',distance=..6]')} run scoreboard players add @s zy.evp 1",
       f"execute if entity @s[tag=zy.evdrift] if entity {CUR.replace(']', ',distance=..6]')} run playsound zy:ui.tick player {CUR} ~ ~ ~ 0.5 1.5",
       "execute if entity @s[tag=zy.evdrift] if score @s zy.evp matches 5.. run function zy:ev/drift_ok",
       "execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evdrift] run function zy:ev/drift_fail",
       "execute if entity @s[tag=zy.evecho] run particle minecraft:dust{color:[0.25,0.9,0.85],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force " + CUR,
       "execute if entity @s[tag=zy.evecho] run particle minecraft:end_rod ~ ~1.2 ~ 0.3 0.5 0.3 0.01 2 force " + CUR,
       "execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evecho] run function zy:ev/echo_miss",
       "execute if entity @s[tag=zy.evcasc] run particle minecraft:dust{color:[1.0,0.35,0.9],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force " + CUR,
       "execute if entity @s[tag=zy.evcasc] run playsound zy:ui.blip player " + CUR + " ~ ~ ~ 0.4 1.2",
       "execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evcasc] run function zy:ev/casc_fail"]
W("ev/tick.mcfunction", tk)

# resolution by touch / packet
ensure_after("emitter/apply.mcfunction", "scoreboard players set @s zy.ehit 0", "tag @s add zy.viapkt")
a = rd("emitter/apply.mcfunction")
if "tag @s remove zy.viapkt" not in a: wr("emitter/apply.mcfunction", a.rstrip("\n") + "\ntag @s remove zy.viapkt\n")
T6 = "execute if entity @e[tag=zy.tgt,tag=zy.evspike,limit=1] if score @s zy.cmode matches 1 run function zy:ev/spike_ok"
ensure_after("seal/touch.mcfunction", T6, "execute if entity @e[tag=zy.tgt,tag=zy.evcasc,limit=1] run function zy:ev/casc_hit")
ensure_after("seal/touch.mcfunction", T6, "execute if entity @e[tag=zy.tgt,tag=zy.evecho,limit=1] if entity @s[tag=zy.viapkt] run function zy:ev/echo_ok")
s = rd("seal/clear.mcfunction")
if "zy.evdrift" not in s:
    wr("seal/clear.mcfunction", s.replace("tag @s remove zy.evintr\n", "tag @s remove zy.evintr\ntag @s remove zy.evdrift\ntag @s remove zy.evecho\ntag @s remove zy.evcasc\n", 1))

# ring + cable colours, HUD timer length
G4 = "execute if score #mode zy.tmp matches 4 run data modify storage zy:m ring.c set value 16764210"
for m, c in ((7, 16734696), (6, 4251856), (5, 10053375)):   # pink, cyan, violet
    ensure_after("ring/glyph.mcfunction", G4, f"execute if score #mode zy.tmp matches {m} run data modify storage zy:m ring.c set value {c}")
FC = 'execute if score @s zy.evt matches 1.. run data modify storage zy:m f set value {r:"1.0",g:"0.8",b:"0.2",s:"1.1"}'
for tag, rgb in (("zy.evcasc", ("1.0", "0.35", "0.9")), ("zy.evecho", ("0.25", "0.9", "0.85")), ("zy.evdrift", ("0.6", "0.4", "1.0"))):
    ensure_after("network/flow_col.mcfunction", FC,
                 f'execute if score @s zy.evt matches 1.. if entity @s[tag={tag}] run data modify storage zy:m f set value {{r:"{rgb[0]}",g:"{rgb[1]}",b:"{rgb[2]}",s:"1.1"}}')
ensure_after("hud/chrono/event.mcfunction", "scoreboard players set #cm zy.tmp 10",
             "execute if entity @e[tag=zy.owned,tag=zy.evcasc,scores={zy.evt=1..},limit=1] run scoreboard players set #cm zy.tmp 15")

# ------------------------------------------------------------------ messages (top plate)
NOTES = {  # note: (msg fn, key, EN, FR, template note for icon/colour, sound, pitch)
    74: ("ev_drift", "zy.hud.note.ev_drift", "NODE DRIFTING ▸ STAY WITHIN 6 BLOCKS", "NŒUD À LA DÉRIVE ▸ RESTE À MOINS DE 6 BLOCS", 65, "alert.drift", 1.2),
    75: ("drift_ok", "zy.hud.note.drift_ok", "NODE STABILISED ▸ SEAL REGENERATED", "NŒUD STABILISÉ ▸ SCEAU RÉGÉNÉRÉ", 67, "net.confirm", 1.3),
    76: ("drift_fail", "zy.hud.note.drift_fail", "NODE DRIFTED ▸ SEAL WEAKENED", "NŒUD PERDU ▸ SCEAU AFFAIBLI", 69, "ui.blip", 0.6),
    77: ("ev_echo", "zy.hud.note.ev_echo", "ECHO ▸ HIT THE CYAN NODE WITH A PACKET", "ÉCHO ▸ TOUCHE LE NŒUD CYAN AVEC UN PAQUET", 65, "net.warp", 1.4),
    78: ("echo_ok", "zy.hud.note.echo_ok", "ECHO CAUGHT ▸ PACKETS REFILLED +FLUX", "ÉCHO CAPTÉ ▸ PAQUETS RECHARGÉS +FLUX", 67, "emitter.ready", 1.0),
    79: ("echo_miss", "zy.hud.note.echo_miss", "ECHO FADED", "ÉCHO DISSIPÉ", 69, "ui.blip", 0.6),
    80: ("ev_casc", "zy.hud.note.ev_casc", "CASCADE ▸ TOUCH BOTH PINK NODES (15 S)", "CASCADE ▸ TOUCHE LES DEUX NŒUDS ROSES (15 S)", 66, "net.surge", 1.0),
    81: ("casc_ok", "zy.hud.note.casc_ok", "CASCADE CONTAINED ▸ ALL SEALS REGENERATED", "CASCADE MAÎTRISÉE ▸ TOUS LES SCEAUX RÉGÉNÉRÉS", 67, "ui.reward", 1.0),
    82: ("casc_fail", "zy.hud.note.casc_fail", "CASCADE BROKE LOOSE ▸ BACKLASH", "CASCADE ÉCHAPPÉE ▸ CHOC EN RETOUR", 70, "net.backlash", 1.0)}
tp = os.path.join(P, "hud", "text.json"); tj = jl(tp)
bar = [x for x in tj["entity_action"]["actions"] if x.get("bar") == "top_center"][0]["text"]
def note_of(e):
    for c in e.get("condition", {}).get("conditions", []):
        if c.get("objective") == "zy.note" and c.get("comparison") == "==": return c["compare_to"]
tmpl = {note_of(e): e for e in bar}
bar[:] = [e for e in bar if note_of(e) not in NOTES]
for n, (fn, k, en, fr, tn, snd, pit) in NOTES.items():
    L(k, en, fr)
    e = json.loads(json.dumps(tmpl[tn]))
    msgpart = [x for x in e["text"]["extra"] if isinstance(x, dict) and "translate" in x][0]
    msgpart["translate"] = k; msgpart["fallback"] = en
    for c in e["condition"]["conditions"]:
        if c.get("objective") == "zy.note": c["compare_to"] = n
    bar.append(e)
    W(f"msg/{fn}.mcfunction", [f"scoreboard players set {CUR} zy.note {n}", f"scoreboard players set {CUR} zy.msg 40",
                               f"execute as {CUR} at @s run playsound zy:{snd} player @s ~ ~ ~ 0.6 {pit}"])
jd(tp, tj)

# ------------------------------------------------------------------ texts
L("zy.badge.void.signature", "§c▸ WARNING §8│ §7While your network is up, a hostile within 24 blocks sometimes locks onto your sigilite signature (every 90-150 s).",
  "§c▸ ALERTE §8│ §7Tant que ton réseau est actif, un hostile à 24 blocs capte parfois ta signature de sigilite (toutes les 90-150 s).")
L("zy.aug.jammer.d", "Hostiles lock onto your sigilite signature every 4-6 min instead of 90-150 s.",
  "Les hostiles captent ta signature de sigilite toutes les 4-6 min au lieu de 90-150 s.")
L("zy.badge.sync.events",
  "§e▸ PROTOCOL Ω §8│ §7About once every 1-2 Minecraft days of active network (more often at high tier), a node lights up. New kinds appear as you level up: §6gold§7 Spike (touch it), §5violet§7 Drift (T1, stay close 5 s), §cred§7 Intrusion (T3, touch it within 10 s), §bcyan§7 Echo (T4, hit it with a packet), §dpink§7 Cascade (T6, touch both nodes within 15 s).",
  "§e▸ PROTOCOLE Ω §8│ §7Environ une fois tous les 1 à 2 jours Minecraft de réseau actif (plus souvent à haut palier), un nœud s'allume. De nouveaux types apparaissent en montant de palier : §6doré§7 Pic (touche-le), §5violet§7 Dérive (P1, reste près 5 s), §crouge§7 Intrusion (P3, touche-le sous 10 s), §bcyan§7 Écho (P4, touche-le avec un paquet), §drose§7 Cascade (P6, touche les deux nœuds sous 15 s).")
L("zy.badge.sync.upkeep",
  "§c§lUPKEEP\n§fSeal wear §8→ §72 min\n§fRight-click the bearer §8→ §7regenerated\n§fEvery 1-2 days §8→ §7network event\n§f§6● Spike §8→ §7right-click it: bonus\n§f§5● Drift §8(T1) §8→ §7stay within 6 blocks\n§f§c● Intrusion §8(T3) §8→ §7right-click within 10 s\n§f§b● Echo §8(T4) §8→ §7Emitter packet\n§f§d● Cascade §8(T6) §8→ §7both nodes within 15 s",
  "§c§lENTRETIEN\n§fUsure d'un sceau §8→ §72 min\n§fClic droit sur le porteur §8→ §7régénéré\n§fTous les 1 à 2 jours §8→ §7événement réseau\n§f§6● Pic §8→ §7clic droit : bonus\n§f§5● Dérive §8(P1) §8→ §7reste à moins de 6 blocs\n§f§c● Intrusion §8(P3) §8→ §7clic droit sous 10 s\n§f§b● Écho §8(P4) §8→ §7paquet d'Émetteur\n§f§d● Cascade §8(P6) §8→ §7les deux nœuds sous 15 s")

L("zy.badge.void.fail",
  "§c§lFAILURES\n§fFlux ≤ 6 §8→ §7§c1 dmg / 3 s§7, far node drops\n§fFlux 0 §8→ §7§cblackout§7, network collapses\n§fLink severed §8→ §7§cbacklash\n§fNetwork up §8→ §7a hostile sometimes hunts you (90-150 s)\n§fBandwidth full §8→ §7Slowness + Fatigue",
  "§c§lPANNES\n§fFlux ≤ 6 §8→ §7§c1 dégât / 3 s§7, nœud lointain coupé\n§fFlux 0 §8→ §7§cblack-out§7, réseau effondré\n§fLien rompu §8→ §7§ccontrecoup\n§fRéseau actif §8→ §7un hostile te traque parfois (90-150 s)\n§fBande pleine §8→ §7Lenteur + Fatigue")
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
            p = os.path.join(root, f); o = jl(p); before = json.dumps(o); sync(o)
            if json.dumps(o) != before: jd(p, o)
print("events applied")
