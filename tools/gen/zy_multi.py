# ZyoN — multiplayer update (run AFTER zy_beta4.py, before zy_check.py; re-runnable on the instance packs).
# Needs Origins 1.55.0+ / Apoli 1.147.0+ (checked against the jars: `origin revoke <targets> <layer>`,
# `origin gui <targets> <layer>`, apoli:action_on_callback entity_action_gained/added/lost, apoli:power_type,
# apoli:invisible, apoli:see_invisible "source": "any", apoli:if_else else_action).
#  1. ZyoN places: at most #slots zy.cfg ZyoN per server (default 3, 0 = no limit), held places survive logouts.
#  2. Between ZyoN: pact partners share Flux and tune each other's seals; interference message; PvP hacking.
#  3. Daily network contracts paid in Resonance (bonus with your pact partner nearby).
#  4. Lasting bearers: a non-ZyoN player bonded for good gets a light passive bonus, the Anchor reaches twice as far.
#  5. Reactions to other origins, from their powers / state: invisible, teleporter, fire-immune, glider.
#  6. The Drift becomes a server boss when 2+ ZyoN are online: it steals seals, beat it together to get them back.
#  7. Three Emitter profiles (Support / Control / Siphon): saved doses, quick switch, shareable with your partner.
#  +  Perception · Erase: erased beings share one layer (no more zy.ghost team, they see ZyoN).
import json, os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
LANG = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy", "lang")
SP = os.path.dirname(os.path.abspath(__file__))
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, ls): wr(p, "\n".join(ls) + "\n")
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
def T(k, color=None, **kw):
    o = {"translate": k, "fallback": EN[k]}
    if color: o["color"] = color
    o.update(kw); return o
def TJ(k, color=None, **kw): return json.dumps(T(k, color, **kw), ensure_ascii=False)
def cmd(c): return {"type": "apoli:execute_command", "command": c}
def seq(*a): return {"type": "apoli:and", "actions": list(a)}
def score(obj, cmp, v, inv=False):
    o = {"type": "apoli:scoreboard", "objective": obj, "comparison": cmp, "compare_to": v}
    if inv: o["inverted"] = True
    return o
def AND(*c): return {"type": "apoli:and", "conditions": list(c)}
def sc(name, obj): return {"score": {"name": name, "objective": obj}}

def patch(path, old, new, marker=None):
    """replace `old` by `new` once in a function file; skipped when `marker` (default: new) is already there"""
    s = rd(path)
    if (marker or new) in s: return
    assert old in s, (path, old[:80]); wr(path, s.replace(old, new, 1))
def append(path, ls, marker):
    s = rd(path)
    if marker in s: return
    wr(path, s.rstrip("\n") + "\n" + "\n".join(ls) + "\n")
def after(path, anchor, ls, marker):
    s = rd(path)
    if marker in s: return
    assert anchor in s, (path, anchor[:80]); wr(path, s.replace(anchor, anchor + "\n" + "\n".join(ls), 1))
def before(path, anchor, ls, marker):
    s = rd(path)
    if marker in s: return
    assert anchor in s, (path, anchor[:80]); wr(path, s.replace(anchor, "\n".join(ls) + "\n" + anchor, 1))

# ------------------------------------------------------------------ plate notes (top-centre notification)
ICON = {"alert": ("\ue302", "#ff5a5a", 0), "warn": ("\ue303", "#ffc040", 1), "info": ("\ue304", "#5ae6ff", 2),
        "net": ("\ue305", "#a569f0", 3), "ok": ("\ue306", "#60dc60", 4)}
NOTES = {}   # n -> (key, kind)
def NOTE(n, key, kind, en, fr): L("zy.hud.note." + key, en, fr); NOTES[n] = ("zy.hud.note." + key, kind)
def msg(n, who="@s", t=40): return [f"scoreboard players set {who} zy.note {n}", f"scoreboard players set {who} zy.msg {t}"]

NOTE(120, "mp_slots_full", "alert", "ZYON PLACES FULL ▸ CHOOSE ANOTHER ORIGIN", "PLACES ZYON PRISES ▸ CHOISIS UNE AUTRE ORIGINE")
NOTE(121, "mp_mate_bearer", "info", "PARTNER'S BEARER ▸ TUNE IT WITH THE EMITTER", "PORTEUR DU PARTENAIRE ▸ RÈGLE-LE À L'ÉMETTEUR")
NOTE(122, "mp_interfered", "warn", "INTERFERENCE ▸ A ZYON TRIED TO SEAL YOUR BEARER", "INTERFÉRENCE ▸ UN ZYON A VISÉ TON PORTEUR")
NOTE(130, "mp_hack_hint", "warn", "PVP ▸ SNEAK TO HACK THIS SEAL", "PVP ▸ ACCROUPIS-TOI POUR PIRATER CE SCEAU")
NOTE(131, "mp_hack_alert", "alert", "INTRUSION ▸ A ZYON IS HACKING ONE OF YOUR SEALS", "INTRUSION ▸ UN ZYON PIRATE UN DE TES SCEAUX")
NOTE(132, "mp_hacking", "net", "HACKING ▸ HOLD THE AIM", "PIRATAGE ▸ GARDE LA VISÉE")
NOTE(133, "mp_hack_stolen", "ok", "SEAL HACKED ▸ IT NOW RUNS ON YOUR NETWORK", "SCEAU PIRATÉ ▸ IL TOURNE SUR TON RÉSEAU")
NOTE(134, "mp_hack_cut", "ok", "SEAL HACKED ▸ NO ROOM, THE LINK IS CUT", "SCEAU PIRATÉ ▸ PAS DE PLACE, LIEN COUPÉ")
NOTE(135, "mp_hack_lost", "alert", "A SEAL WAS HACKED AWAY FROM YOUR NETWORK", "UN SCEAU T'A ÉTÉ PIRATÉ")
NOTE(140, "mp_ct_new", "info", "NEW NETWORK CONTRACT ▸ DETAILS IN CHAT", "NOUVEAU CONTRAT RÉSEAU ▸ DÉTAILS DANS LE CHAT")
NOTE(141, "mp_ct_done", "ok", "CONTRACT FULFILLED ▸ RESONANCE PAID", "CONTRAT REMPLI ▸ RÉSONANCE VERSÉE")
NOTE(142, "mp_ct_duo", "ok", "CONTRACT FULFILLED AS A DUO ▸ +50 % RESONANCE", "CONTRAT REMPLI EN DUO ▸ +50 % DE RÉSONANCE")
NOTE(150, "mp_boss", "alert", "THE DRIFT HAS MANIFESTED ▸ DEFEAT IT TOGETHER", "LA DÉRIVE S'EST INCARNÉE ▸ ABATTEZ-LA ENSEMBLE")
NOTE(151, "mp_boss_steal", "alert", "THE DRIFT STOLE A SEAL ▸ -1 SLOT UNTIL IT FALLS", "LA DÉRIVE A VOLÉ UN SCEAU ▸ -1 PLACE JUSQU'À SA CHUTE")
NOTE(152, "mp_boss_won", "ok", "THE DRIFT IS DEFEATED ▸ SEALS RECOVERED", "LA DÉRIVE EST VAINCUE ▸ SCEAUX RÉCUPÉRÉS")
NOTE(153, "mp_boss_gone", "warn", "THE DRIFT FADED AWAY ▸ SLOTS RESTORED", "LA DÉRIVE S'EST DISSIPÉE ▸ PLACES RENDUES")
NOTE(160, "mp_prof1", "info", "PROFILE ▸ SUPPORT", "PROFIL ▸ SOUTIEN")
NOTE(161, "mp_prof2", "info", "PROFILE ▸ CONTROL", "PROFIL ▸ CONTRÔLE")
NOTE(162, "mp_prof3", "info", "PROFILE ▸ SIPHON", "PROFIL ▸ SIPHON")
NOTE(163, "mp_prof0", "info", "PROFILE OFF ▸ DOSES KEPT AS THEY ARE", "PROFIL COUPÉ ▸ DOSAGES CONSERVÉS")
NOTE(164, "mp_prof_saved", "ok", "PROFILE SAVED ▸ DOSES OF THE LAST TUNED BEARER", "PROFIL ENREGISTRÉ ▸ DOSAGES DU DERNIER PORTEUR")
NOTE(165, "mp_prof_sent", "ok", "PROFILE SENT TO YOUR PARTNER", "PROFIL ENVOYÉ À TON PARTENAIRE")
NOTE(166, "mp_prof_got", "net", "YOUR PARTNER SENT YOU A PROFILE", "TON PARTENAIRE T'A ENVOYÉ UN PROFIL")
NOTE(167, "mp_no_mate", "warn", "NO PACT PARTNER ONLINE", "AUCUN PARTENAIRE DE PACTE EN LIGNE")
NOTE(168, "mp_prof_none", "warn", "NO PROFILE ACTIVE ▸ PICK ONE FIRST", "AUCUN PROFIL ACTIF ▸ CHOISIS-EN UN")
NOTE(169, "mp_prof_noaim", "warn", "NOTHING TO SAVE ▸ TUNE A BEARER FIRST", "RIEN À ENREGISTRER ▸ RÈGLE D'ABORD UN PORTEUR")

F_ = {}
def FN(path, ls): F_[path] = ls

# ================================================================== objectives / constants
OBJ = ["zy.slot", "zy.dnt", "zy.mate", "zy.mid", "zy.fsh", "zy.hkp", "zy.hku", "zy.ct", "zy.ctp", "zy.ctd", "zy.ctday",
       "zy.lbo", "zy.lres", "zy.lbl", "zy.rvt", "zy.tpk", "zy.tpx", "zy.tpy", "zy.tpz", "zy.tpt", "zy.stol", "zy.bft",
       "zy.gld", "zy.prof"] + [f"zy.pf{p}{c}" for p in (1, 2, 3) for c in range(9)]
lp = os.path.join(F, "load.mcfunction"); s = open(lp, encoding="utf-8").read()
add = [f"scoreboard objectives add {o} dummy" for o in OBJ if f"scoreboard objectives add {o} dummy" not in s]
init = ["# multiplayer (zy_multi.py)",
        "execute unless score #slots zy.cfg matches -1.. run scoreboard players set #slots zy.cfg 3",
        "scoreboard players add #held zy.slot 0",
        "execute unless data storage zy:slots names run data modify storage zy:slots names set value []",
        "team add zy.drift", "team modify zy.drift color dark_purple"]
if add: s = s.replace("scoreboard objectives add zy.mpage dummy", "scoreboard objectives add zy.mpage dummy\n" + "\n".join(add), 1)
if "# multiplayer (zy_multi.py)" not in s: s = s.rstrip("\n") + "\n" + "\n".join(init) + "\n"
open(lp, "w", encoding="utf-8", newline="\n").write(s)

# ================================================================== 1. ZyoN places
L("zy.mp.slots.full", "◆ All ZyoN places on this server are taken (%s/%s). Choose another origin.",
  "◆ Toutes les places de ZyoN de ce serveur sont prises (%s/%s). Choisis une autre origine.")
L("zy.mp.admin.slots", "ZyoN places: %s held / %s (0 = no limit)", "Places ZyoN : %s prises / %s (0 = sans limite)")
L("zy.mp.admin.holders", "Holders (online or not): ", "Titulaires (en ligne ou non) : ")
L("zy.mp.admin.freed", "Place freed: %s", "Place libérée : %s")
L("zy.mp.admin.not_holder", "%s does not hold a ZyoN place.", "%s n'a pas de place de ZyoN.")
L("zy.mp.admin.online", "%s is online: use /origin revoke %s origins:origin to take the origin away (this frees the place).",
  "%s est en ligne : utilise /origin revoke %s origins:origin pour lui retirer l'origine (cela libère la place).")
L("zy.mp.admin.reset", "ZyoN places recounted from the ZyoN online now.", "Places ZyoN recomptées à partir des ZyoN en ligne.")
NAME = ["execute at @s run summon minecraft:item_display ~ ~ ~ {Tags:[\"zy.nm\"]}",
        "loot replace entity @e[type=minecraft:item_display,tag=zy.nm,limit=1] contents loot zy:slots/head",
        "data modify storage zy:slots e set value {n:\"?\"}",
        "data modify storage zy:slots e.n set from entity @e[type=minecraft:item_display,tag=zy.nm,limit=1] item.components.\"minecraft:profile\".name",
        "kill @e[type=minecraft:item_display,tag=zy.nm]"]
FN("slots/name", ["# as a player: storage zy:slots e.n = their name (player head trick)"] + NAME)
FN("slots/unlist", ["$data remove storage zy:slots names[{n:\"$(n)\"}]"])
FN("slots/claim", ["# as a ZyoN player (power zy:slot, origin gained or player loaded): take a place or be refused",
                   "execute if score @s zy.slot matches 1 run return 0",
                   "execute if entity @s[tag=zy.deny] run return 0",
                   "execute if score #slots zy.cfg matches 1.. if score #held zy.slot >= #slots zy.cfg run return run function zy:slots/deny",
                   "function zy:slots/take"])
FN("slots/take", ["scoreboard players set @s zy.slot 1", "scoreboard players add #held zy.slot 1",
                  "function zy:slots/name", "function zy:slots/unlist with storage zy:slots e",
                  "data modify storage zy:slots names append from storage zy:slots e"])
FN("slots/deny", ["tag @s add zy.deny", "scoreboard players set @s zy.dnt 60"] + msg(120, t=60) +
   [f'tellraw @s ["", {TJ("zy.mp.slots.full", "#ff5a5a", **{"with": [sc("#held", "zy.slot"), sc("#slots", "zy.cfg")]})}]',
    "execute at @s run playsound zy:alert.critical player @s ~ ~ ~ 0.7 0.8"])
FN("slots/deny_tick", ["# 3 s to read the plate, then the origin is taken back and the choice screen reopens",
                       "scoreboard players remove @s zy.dnt 1",
                       "execute if score @s zy.dnt matches 1.. run return 0",
                       "tag @s remove zy.deny",
                       "origin revoke @s origins:origin",
                       "origin gui @s origins:origin"])
FN("slots/release", ["# as a player losing the ZyoN origin (power zy:slot)",
                     "execute unless score @s zy.slot matches 1 run return 0",
                     "scoreboard players set @s zy.slot 0", "scoreboard players remove #held zy.slot 1",
                     "execute if score #held zy.slot matches ..-1 run scoreboard players set #held zy.slot 0",
                     "function zy:slots/name", "function zy:slots/unlist with storage zy:slots e"])
jd(os.path.join(D, "loot_table", "slots", "head.json"), {"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": [
    {"type": "minecraft:item", "name": "minecraft:player_head", "functions": [{"function": "minecraft:fill_player_head", "entity": "this"}]}]}]})
jd(os.path.join(P, "slot.json"), {"type": "apoli:action_on_callback", "hidden": True,
    "entity_action_gained": cmd("function zy:slots/claim"),
    "entity_action_added": cmd("function zy:slots/claim"),
    "entity_action_lost": cmd("function zy:slots/release")})
patch("origin/fresh.mcfunction", "function zy:core/init", "execute if entity @s[tag=zy.deny] run return 0\nfunction zy:core/init",
      marker="tag=zy.deny")
LIST = (f'tellraw @s ["", {TJ("zy.mp.admin.slots", "aqua", **{"with": [sc("#held", "zy.slot"), sc("#slots", "zy.cfg")]})}, "\\n", '
        f'{TJ("zy.mp.admin.holders", "gray")}, {{"nbt": "names[].n", "storage": "zy:slots", "separator": ", ", "color": "white"}}]')
FN("admin/slots", ["# op: /function zy:admin/slots {n:3}  (0 = no limit). Same as /scoreboard players set #slots zy.cfg <n>",
                   "$scoreboard players set #slots zy.cfg $(n)", LIST])
FN("admin/slots_list", ["# op: places held and their holders", LIST])
FN("admin/slot_free", ["# op: /function zy:admin/slot_free {name:\"Player\"}  frees the place of an absent player",
                       f'$execute unless score $(name) zy.slot matches 1 run return run tellraw @s ["", {TJ("zy.mp.admin.not_holder", "red", **{"with": ["$(name)"]})}]',
                       f'$execute if entity @a[name=$(name),tag=zy.z] run return run tellraw @s ["", {TJ("zy.mp.admin.online", "gold", **{"with": ["$(name)", "$(name)"]})}]',
                       "$scoreboard players set $(name) zy.slot 0",
                       "scoreboard players remove #held zy.slot 1",
                       "execute if score #held zy.slot matches ..-1 run scoreboard players set #held zy.slot 0",
                       "$data remove storage zy:slots names[{n:\"$(name)\"}]",
                       f'$tellraw @s ["", {TJ("zy.mp.admin.freed", "green", **{"with": ["$(name)"]})}]'])
FN("admin/slots_reset", ["# op: forget every place, then give one to each ZyoN online now (even above the limit)",
                         "scoreboard players reset * zy.slot", "scoreboard players set #held zy.slot 0",
                         "data modify storage zy:slots names set value []",
                         "execute as @a[tag=zy.z] run function zy:slots/take",
                         f'tellraw @s ["", {TJ("zy.mp.admin.reset", "green")}]', LIST])

# ================================================================== 2. between ZyoN: partners, interference, PvP hacking
FN("multi/team/pairs", ["# ZyoN partners = one trusts the other (zy.trust = pact id). zy.mate = partner's pact id, zy.mid = their zy.id",
                        "scoreboard players reset @a zy.mate", "scoreboard players reset @a zy.mid",
                        "execute as @a[tag=zy.z,scores={zy.trust=1..}] run function zy:multi/team/pair"])
FN("multi/team/pair", ["scoreboard players operation #t zy.tmp = @s zy.trust",
                       "scoreboard players operation #me zy.tmp = @s zy.pid",
                       "scoreboard players operation #mi zy.tmp = @s zy.id",
                       "tag @s add zy.pme",
                       "execute as @a[tag=zy.z,tag=!zy.pme] if score @s zy.pid = #t zy.tmp run function zy:multi/team/pair2",
                       "tag @s remove zy.pme"])
FN("multi/team/pair2", ["scoreboard players operation @s zy.mate = #me zy.tmp",
                        "scoreboard players operation @s zy.mid = #mi zy.tmp",
                        "scoreboard players operation @a[tag=zy.pme,limit=1] zy.mate = @s zy.pid",
                        "scoreboard players operation @a[tag=zy.pme,limit=1] zy.mid = @s zy.id"])
FN("multi/team/share", ["# every 2 s, within 48 blocks: the richer partner gives 1 Flux, the other gets 0.8",
                        "scoreboard players add @s zy.fsh 1",
                        "execute if score @s zy.fsh matches ..1 run return 0",
                        "scoreboard players set @s zy.fsh 0",
                        "scoreboard players operation #mp zy.tmp = @s zy.mate",
                        "execute as @a[tag=zy.z,distance=..48] if score @s zy.pid = #mp zy.tmp run tag @s add zy.mfx",
                        "execute unless entity @a[tag=zy.mfx,limit=1] run return 0",
                        "scoreboard players operation #d zy.tmp = @s zy.food",
                        "scoreboard players operation #d zy.tmp -= @a[tag=zy.mfx,limit=1] zy.food",
                        "execute if score #d zy.tmp matches 4.. run function zy:multi/team/give",
                        "tag @a[tag=zy.mfx] remove zy.mfx"])
FN("multi/team/give", ["scoreboard players add @s zy.cost 10",
                       "scoreboard players add @a[tag=zy.mfx,limit=1] zy.gain 8",
                       "particle minecraft:dust{color:[1.0,0.75,0.25],scale:0.8} ~ ~1 ~ 0.3 0.5 0.3 0 6 force",
                       "execute at @a[tag=zy.mfx,limit=1] run particle minecraft:dust{color:[1.0,0.75,0.25],scale:0.8} ~ ~1 ~ 0.3 0.5 0.3 0 6 force"])
FN("multi/team/tun", ["# as a ZyoN with the Emitter in hand (link/aim): zy.tun = beings the ray may pick:",
                      "# your bearers, your partner's (zy.tunm, tunable) and, in PvP, the others' (zy.tunx, hackable)",
                      "tag @e[tag=zy.tun] remove zy.tun", "tag @e[tag=zy.tunm] remove zy.tunm", "tag @e[tag=zy.tunx] remove zy.tunx",
                      "scoreboard players operation #to zy.tmp = @s zy.id",
                      "execute as @e[tag=zy.m] if score @s zy.owner = #to zy.tmp run tag @s add zy.tun",
                      "scoreboard players operation #tm zy.tmp = @s zy.mid",
                      "execute if score @s zy.mid matches 1.. as @e[tag=zy.m,tag=!zy.tun] if score @s zy.owner = #tm zy.tmp run tag @s add zy.tunm",
                      "tag @e[tag=zy.tunm] add zy.tun",
                      "execute if score #pvp zy.cfg matches 1 run tag @e[tag=zy.m,tag=!zy.tun,distance=..48] add zy.tunx",
                      "tag @e[tag=zy.tunx] add zy.tun"])
FN("multi/team/interfere", ["# as a being already sealed by another ZyoN (seal/place_check), zy.cur = the ZyoN who tried",
                            "scoreboard players operation #fo zy.tmp = @s zy.owner",
                            "execute if score @a[tag=zy.cur,limit=1] zy.mid = #fo zy.tmp run return run function zy:multi/team/mate_bearer",
                            "function zy:msg/foreign",
                            "execute as @a[tag=zy.z] if score @s zy.id = #fo zy.tmp run function zy:multi/team/interfered",
                            "return 0"])
FN("multi/team/mate_bearer", msg(121, "@a[tag=zy.cur,limit=1]") +
   ["execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.select player @s ~ ~ ~ 0.5 1.4", "return 0"])
FN("multi/team/interfered", msg(122) + ["execute at @s run playsound zy:alert.glitch player @s ~ ~ ~ 0.5 1.2"])
# PvP hacking
FN("multi/hack/aim", ["# as a ZyoN aiming at another ZyoN's bearer with the Emitter, PvP mode (link/aim)",
                      "scoreboard players set @s zy.lcard 0",
                      "scoreboard players operation @s zy.hkp = #hkp zy.tmp",
                      "scoreboard players operation #u zy.tmp = @e[tag=zy.lsel,limit=1] zy.uid",
                      "execute unless score @s zy.hku = #u zy.tmp run scoreboard players set @s zy.hkp 0",
                      "scoreboard players operation @s zy.hku = #u zy.tmp",
                      "execute at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,0.25,0.25],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 4 force @s",
                      "execute unless predicate zy:sneaking run scoreboard players set @s zy.hkp 0",
                      "execute unless predicate zy:sneaking run return run function zy:multi/hack/hint",
                      "execute if score @s zy.food matches ..6 run return run function zy:emitter/deny_flux",
                      "scoreboard players add @s zy.hkp 1",
                      "execute if score @s zy.hkp matches 1 run function zy:multi/hack/alert",
                      "# 3 s, 5 s against a Firewall",
                      "scoreboard players set #hg zy.tmp 60",
                      "scoreboard players operation #ho zy.tmp = @e[tag=zy.lsel,limit=1] zy.owner",
                      "execute as @a[tag=zy.z] if score @s zy.id = #ho zy.tmp if score @s zy.a14 matches 1 run scoreboard players set #hg zy.tmp 100",
                      "scoreboard players operation #hm zy.tmp = @s zy.hkp",
                      "scoreboard players operation #hm zy.tmp %= #k5 zy.tmp",
                      "execute if score #hm zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:electric_spark ~ ~1 ~ 0.3 0.6 0.3 0.2 6 force",
                      "execute if score #hm zy.tmp matches 0 run playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.6"] +
   msg(132, t=6) +
   ["execute if score @s zy.hkp >= #hg zy.tmp run function zy:multi/hack/done",
    "function zy:tune/push"])
FN("multi/hack/hint", msg(130, t=6) + ["function zy:tune/push"])
FN("multi/hack/alert", ["execute as @a[tag=zy.z] if score @s zy.id = #ho zy.tmp at @s run function zy:multi/hack/alarm"])
FN("multi/hack/alarm", msg(131, t=60) + ["playsound zy:alert.intrusion player @s ~ ~ ~ 0.7 1"])
FN("multi/hack/done", ["scoreboard players set @s zy.hkp 0",
                       "scoreboard players add @s zy.cost 30",
                       "tag @e[tag=zy.lsel,limit=1] add zy.hkt",
                       "scoreboard players operation #ho zy.tmp = @e[tag=zy.hkt,limit=1] zy.owner",
                       "# you take it when your network has room for all its seals (never a Transfusion), otherwise it is cut",
                       "scoreboard players operation #room zy.tmp = @s zy.cap",
                       "scoreboard players operation #room zy.tmp -= @s zy.count",
                       "scoreboard players set #steal zy.tmp 0",
                       "execute if score #room zy.tmp >= @e[tag=zy.hkt,limit=1] zy.stack unless entity @e[tag=zy.hkt,tag=zy.s6] run scoreboard players set #steal zy.tmp 1",
                       "execute as @a[tag=zy.z] if score @s zy.id = #ho zy.tmp at @s run function zy:multi/hack/victim",
                       "execute if score #steal zy.tmp matches 1 run function zy:multi/hack/steal",
                       "execute if score #steal zy.tmp matches 0 as @e[tag=zy.hkt] at @s run function zy:multi/hack/cut",
                       "execute if score #steal zy.tmp matches 0 run function zy:multi/hack/cut_msg",
                       "tag @e[tag=zy.hkt] remove zy.hkt",
                       "scoreboard players add @s zy.sync 10"])
FN("multi/hack/steal", ["scoreboard players operation #hid zy.tmp = @s zy.id",
                        "scoreboard players operation @e[tag=zy.hkt] zy.owner = #hid zy.tmp",
                        "scoreboard players operation #u zy.tmp = @e[tag=zy.hkt,limit=1] zy.uid",
                        "execute as @e[type=minecraft:item_display,tag=zy.ring] if score @s zy.uid = #u zy.tmp run scoreboard players operation @s zy.owner = #hid zy.tmp",
                        "scoreboard players set @e[tag=zy.hkt] zy.integ 120",
                        "tag @e[tag=zy.hkt] add zy.owned", "tag @e[tag=zy.hkt] add zy.mine",
                        "scoreboard players add @s zy.res 200",
                        "execute at @e[tag=zy.hkt,limit=1] run particle minecraft:electric_spark ~ ~1 ~ 0.4 0.8 0.4 0.4 40 force",
                        "execute at @e[tag=zy.hkt,limit=1] run playsound zy:net.surge player @a ~ ~ ~ 0.8 1.4"] + msg(133))
FN("multi/hack/cut", ["particle minecraft:smoke ~ ~1 ~ 0.3 0.6 0.3 0.02 20 force",
                      "playsound zy:seal.shatter player @a ~ ~ ~ 0.8 1.2", "function zy:seal/clear"])
FN("multi/hack/cut_msg", msg(134))
FN("multi/hack/victim", msg(135, t=60) + ["scoreboard players remove @s zy.sync 10",
                                           "playsound zy:net.backlash player @s ~ ~ ~ 0.7 1"])

# ================================================================== 3. daily contracts
L("zy.mp.ct.t1", "◆ Today's network contract: keep %s bearers linked for %s min (in total).",
  "◆ Contrat réseau du jour : garde %s porteurs liés pendant %s min (au total).")
L("zy.mp.ct.t2", "◆ Today's network contract: siphon %s Flux.", "◆ Contrat réseau du jour : siphonne %s Flux.")
L("zy.mp.ct.t3", "◆ Today's network contract: master %s network events.", "◆ Contrat réseau du jour : maîtrise %s événements réseau.")
L("zy.mp.ct.reward", "   Reward: %s Resonance, +50 % if your pact partner is with you (48 blocks).",
  "   Récompense : %s de Résonance, +50 % si ton partenaire de pacte est avec toi (48 blocs).")
L("zy.mp.ct.prog", "   Progress: %s / %s", "   Progression : %s / %s")
L("zy.mp.ct.done", "   Already fulfilled today.", "   Déjà rempli aujourd'hui.")
L("zy.mp.ct.paid", "◆ Contract fulfilled: +%s Resonance.", "◆ Contrat rempli : +%s de Résonance.")
L("zy.mp.ct.mate", "◆ Your partner fulfilled their contract with you: +300 Resonance.",
  "◆ Ton partenaire a rempli son contrat avec toi : +300 de Résonance.")
FN("multi/ct/new", ["# a new Minecraft day: a new contract for every ZyoN",
                    "scoreboard players operation #cday zy.ct = #day zy.ct",
                    "execute store result score #ctype zy.ct run random value 1..3",
                    "execute store result score #cn zy.ct run random value 2..3",
                    "execute store result score #cmin zy.ct run random value 4..8",
                    "execute if score #ctype zy.ct matches 1 run scoreboard players operation #cgoal zy.ct = #cmin zy.ct",
                    "execute if score #ctype zy.ct matches 1 run scoreboard players operation #cgoal zy.ct *= #60 zy.tmp",
                    "execute if score #ctype zy.ct matches 1 run scoreboard players set #crew zy.ct 1200",
                    "execute store result score #cflux zy.ct run random value 15..30",
                    "execute if score #ctype zy.ct matches 2 run scoreboard players operation #cgoal zy.ct = #cflux zy.ct",
                    "execute if score #ctype zy.ct matches 2 run scoreboard players operation #cgoal zy.ct *= #10 zy.tmp",
                    "execute if score #ctype zy.ct matches 2 run scoreboard players set #crew zy.ct 1500",
                    "execute if score #ctype zy.ct matches 3 run scoreboard players operation #cgoal zy.ct = #cn zy.ct",
                    "execute if score #ctype zy.ct matches 3 run scoreboard players set #crew zy.ct 1500"])
FN("multi/ct/reset", ["scoreboard players operation @s zy.ctday = #cday zy.ct", "scoreboard players set @s zy.ctp 0",
                      "scoreboard players set @s zy.ctd 0", "function zy:multi/ct/announce"])
def ct_lines():
    return [f'execute if score #ctype zy.ct matches 1 run tellraw @s ["", {TJ("zy.mp.ct.t1", "#5ae6ff", **{"with": [sc("#cn", "zy.ct"), sc("#cmin", "zy.ct")]})}]',
            f'execute if score #ctype zy.ct matches 2 run tellraw @s ["", {TJ("zy.mp.ct.t2", "#5ae6ff", **{"with": [sc("#cflux", "zy.ct")]})}]',
            f'execute if score #ctype zy.ct matches 3 run tellraw @s ["", {TJ("zy.mp.ct.t3", "#5ae6ff", **{"with": [sc("#cn", "zy.ct")]})}]',
            "function zy:multi/ct/rew",
            f'tellraw @s ["", {TJ("zy.mp.ct.reward", "gray", **{"with": [sc("#rw", "zy.tmp")]})}]']
FN("multi/ct/rew", ["# #rw = reward of the day for this ZyoN: base + 300 per tier",
                    "scoreboard players set #k zy.tmp 300",
                    "scoreboard players operation #rw zy.tmp = @s zy.tier",
                    "scoreboard players operation #rw zy.tmp *= #k zy.tmp",
                    "scoreboard players operation #rw zy.tmp += #crew zy.ct"])
FN("multi/ct/announce", msg(140, t=60) + ["execute at @s run playsound zy:ui.open player @s ~ ~ ~ 0.6 1.2"] + ct_lines())
FN("multi/ct/status", ["# /trigger zy.cfg set 6"] + ct_lines() +
   ["scoreboard players operation #pv zy.tmp = @s zy.ctp", "scoreboard players operation #pg zy.tmp = #cgoal zy.ct",
    "execute if score #ctype zy.ct matches 1 run scoreboard players operation #pv zy.tmp /= #60 zy.tmp",
    "execute if score #ctype zy.ct matches 1 run scoreboard players operation #pg zy.tmp /= #60 zy.tmp",
    "execute if score #ctype zy.ct matches 2 run scoreboard players operation #pv zy.tmp /= #10 zy.tmp",
    "execute if score #ctype zy.ct matches 2 run scoreboard players operation #pg zy.tmp /= #10 zy.tmp",
    f'execute unless score @s zy.ctd matches 1 run tellraw @s ["", {TJ("zy.mp.ct.prog", "gray", **{"with": [sc("#pv", "zy.tmp"), sc("#pg", "zy.tmp")]})}]',
    f'execute if score @s zy.ctd matches 1 run tellraw @s ["", {TJ("zy.mp.ct.done", "#60dc60")}]'])
FN("multi/ct/second", ["# as a ZyoN, every second (core tick context)",
                       "execute unless score #cday zy.ct matches -2147483648.. run return 0",
                       "execute unless score @s zy.ctday = #cday zy.ct run function zy:multi/ct/reset",
                       "execute if score @s zy.ctd matches 1 run return 0",
                       "execute store result score #nb zy.tmp if entity @e[tag=zy.mine,tag=!zy.cur]",
                       "execute if score #ctype zy.ct matches 1 if score #nb zy.tmp >= #cn zy.ct run scoreboard players add @s zy.ctp 1",
                       "execute if score @s zy.ctp >= #cgoal zy.ct run function zy:multi/ct/done"])
FN("multi/ct/done", ["scoreboard players set @s zy.ctd 1",
                     "function zy:multi/ct/rew",
                     "scoreboard players operation #mp zy.tmp = @s zy.mate",
                     "execute if score @s zy.mate matches 1.. as @a[tag=zy.z,distance=..48] if score @s zy.pid = #mp zy.tmp run tag @s add zy.ctm",
                     "scoreboard players set #duo zy.tmp 0",
                     "execute if entity @a[tag=zy.ctm,limit=1] run scoreboard players set #duo zy.tmp 1",
                     "scoreboard players set #k3 zy.tmp 3",
                     "execute if score #duo zy.tmp matches 1 run scoreboard players operation #rw zy.tmp *= #k3 zy.tmp",
                     "execute if score #duo zy.tmp matches 1 run scoreboard players operation #rw zy.tmp /= #2 zy.tmp",
                     "scoreboard players operation @s zy.res += #rw zy.tmp",
                     "scoreboard players add @s zy.sync 20",
                     "scoreboard players add @a[tag=zy.ctm] zy.res 300",
                     f'tellraw @a[tag=zy.ctm] ["", {TJ("zy.mp.ct.mate", "#60dc60")}]',
                     "tag @a[tag=zy.ctm] remove zy.ctm",
                     f'tellraw @s ["", {TJ("zy.mp.ct.paid", "#60dc60", **{"with": [sc("#rw", "zy.tmp")]})}]',
                     "execute if score #duo zy.tmp matches 0 run scoreboard players set @s zy.note 141",
                     "execute if score #duo zy.tmp matches 1 run scoreboard players set @s zy.note 142",
                     "scoreboard players set @s zy.msg 60",
                     "playsound zy:ui.reward player @s ~ ~ ~ 0.8 1"])
FN("admin/contract_new", ["# op: draw a new contract of the day now", "function zy:multi/ct/new",
                          "scoreboard players reset @a zy.ctday"])

# ================================================================== 4. lasting bearers
L("zy.mp.bond.btn", "[LASTING BOND]", "[LIEN DURABLE]")
L("zy.mp.bond.hover", "Accept and stay a bearer for good: a little of the network's Resonance flows into you.",
  "Accepter et rester porteur pour de bon : un peu de la Résonance du réseau coule en toi.")
L("zy.mp.bond.gui", "Lasting bond", "Lien durable")
L("zy.mp.bond.gui_body", "Lasting bond: while this ZyoN's seal is on you, you share a little of its Resonance (light passive bonus) and its Anchor reaches you twice as far.",
  "Lien durable : tant que le sceau de ce ZyoN est sur toi, tu partages un peu de sa Résonance (léger bonus passif) et son Ancre t'atteint deux fois plus loin.")
L("zy.mp.bond.sworn", "◆ Lasting bond sealed: stay linked to share its Resonance (Luck, then Haste, then Hero of the Village).",
  "◆ Lien durable scellé : reste lié pour partager sa Résonance (Chance, puis Célérité, puis Héros du village).")
L("zy.mp.bond.told", " is now your lasting bearer: your Anchor reaches them twice as far.",
  " est désormais ton porteur durable : ton Ancre l'atteint deux fois plus loin.")
L("zy.mp.bond.level", "◆ Lasting bond, level %s: the shared Resonance grows in you.",
  "◆ Lien durable, niveau %s : la Résonance partagée grandit en toi.")
FN("multi/bond/chat", ["# [LASTING BOND] in the chat (/trigger zy.ok set -3)",
                       "execute unless score @s zy.req matches 1.. run return run function zy:pact/rearm",
                       "scoreboard players operation @s zy.lbo = @s zy.req",
                       "scoreboard players operation @s zy.ok = @s zy.req",
                       "function zy:pact/accept"])
FN("multi/bond/sworn", [f'tellraw @s ["", {TJ("zy.mp.bond.sworn", "#a569f0")}]',
                        "tag @s add zy.bme",
                        "scoreboard players operation #bp zy.tmp = @s zy.lbo",
                        f'execute as @a[tag=zy.z] if score @s zy.pid = #bp zy.tmp run tellraw @s ["", {{"text": "◆ ", "color": "#a569f0"}}, {{"selector": "@a[tag=zy.bme,limit=1]", "color": "white"}}, {TJ("zy.mp.bond.told", "gray")}]',
                        "tag @s remove zy.bme"])
FN("multi/bond/tick", ["# as a lasting bearer sealed by their ZyoN (zy.cur), every second",
                       "tag @s add zy.far",
                       "scoreboard players add @s zy.lres 1",
                       "scoreboard players set #bl zy.tmp 0",
                       "execute if score @s zy.lres matches 600.. run scoreboard players set #bl zy.tmp 1",
                       "execute if score @s zy.lres matches 3600.. run scoreboard players set #bl zy.tmp 2",
                       "execute if score @s zy.lres matches 14400.. run scoreboard players set #bl zy.tmp 3",
                       "execute unless score @s zy.lbl matches 0.. run scoreboard players set @s zy.lbl 0",
                       "execute if score #bl zy.tmp > @s zy.lbl run function zy:multi/bond/level",
                       "scoreboard players operation @s zy.lbl = #bl zy.tmp",
                       "effect give @s[scores={zy.lbl=1..}] minecraft:luck 3 0 true",
                       "effect give @s[scores={zy.lbl=2..}] minecraft:haste 3 0 true",
                       "effect give @s[scores={zy.lbl=3..}] minecraft:hero_of_the_village 3 0 true"])
FN("multi/bond/level", [f'tellraw @s ["", {TJ("zy.mp.bond.level", "#a569f0", **{"with": [sc("#bl", "zy.tmp")]})}]',
                        "execute at @s run playsound zy:tier.up player @s ~ ~ ~ 0.5 1.4"])
patch("pact/neg.mcfunction", "power revoke @s zy:pact\n",
      "power revoke @s zy:pact\nexecute if score @s zy.ok matches -3 run return run function zy:multi/bond/chat\n", marker="zy:multi/bond/chat")
patch("pact/accept.mcfunction", "scoreboard players operation @s zy.trust = @s zy.ok\n",
      "scoreboard players operation @s zy.trust = @s zy.ok\nexecute unless score @s zy.lbo = @s zy.trust run scoreboard players reset @s zy.lbo\n"
      "execute if score @s zy.lbo matches 1.. run function zy:multi/bond/sworn\n", marker="zy:multi/bond/sworn")
append("pact/revoke.mcfunction", ["scoreboard players reset @s zy.lbo", "scoreboard players reset @s zy.lbl"], "reset @s zy.lbo")
s = rd("pact/ask_msg.mcfunction")
if "zy.mp.bond.btn" not in s:
    btn = json.dumps(T("zy.mp.bond.btn", "#a569f0", bold=True, clickEvent={"action": "run_command", "value": "/trigger zy.ok set -3"},
                       hoverEvent={"action": "show_text", "contents": T("zy.mp.bond.hover")}), ensure_ascii=False)
    old = '"   ", {"translate": "zy.pact.refuse"'
    assert old in s
    wr("pact/ask_msg.mcfunction", s.replace(old, f'"   ", {btn}, {old}', 1))
# pact window: a third button
pp = os.path.join(P, "pact.json"); pj = jl(pp); gui = pj["menu"]
close = {"type": "apoli:close_gui", "gui": "zy:pact_menu"}
gui["width"], gui["height"] = 270, 112
gui["elements"] = [
    {"type": "apoli:text", "text": {"translate": "zy.pact.gui_title", "fallback": "NETWORK PACT", "color": "#5ae6ff", "bold": True},
     "anchor": "top", "y": 8, "centered": True, "width": 250},
    {"type": "apoli:text", "text": ["", {"translate": "zy.pact.gui_body", "fallback": "", "color": "gray"}, "\n", T("zy.mp.bond.gui_body", "#c896ff")],
     "x": 10, "y": 22, "width": 250},
    {"type": "apoli:button", "text": {"translate": "zy.pact.gui_accept", "fallback": "Accept"}, "anchor": "bottom", "x": -88, "y": -8, "width": 80,
     "text_color": "#60DC60", "hover_text_color": "#FFFFFF",
     "action_on_press": seq(cmd("scoreboard players reset @s zy.lbo"), cmd("scoreboard players operation @s zy.ok = @s zy.req"), close)},
    {"type": "apoli:button", "text": T("zy.mp.bond.gui"), "anchor": "bottom", "x": 0, "y": -8, "width": 88,
     "text_color": "#C896FF", "hover_text_color": "#FFFFFF",
     "action_on_press": seq(cmd("scoreboard players operation @s zy.lbo = @s zy.req"), cmd("scoreboard players operation @s zy.ok = @s zy.req"), close)},
    {"type": "apoli:button", "text": {"translate": "zy.pact.gui_refuse", "fallback": "Refuse"}, "anchor": "bottom", "x": 88, "y": -8, "width": 80,
     "text_color": "#FF5A5A", "hover_text_color": "#FFFFFF",
     "action_on_press": seq(cmd("scoreboard players set @s zy.ok -2"), close)}]
jd(pp, pj)

# ================================================================== 5. reactions to other origins (powers / state, never names)
jd(os.path.join(D, "tags", "entity_type", "teleporters.json"), {"values": ["minecraft:enderman", "minecraft:shulker", "minecraft:endermite"]})
def flag(cond, tag): return {"type": "apoli:if_else", "condition": cond, "if_action": cmd(f"tag @s add {tag}"), "else_action": cmd(f"tag @s remove {tag}")}
jd(os.path.join(P, "multi", "scan.json"), {"type": "apoli:action_over_time", "hidden": True, "interval": 20, "entity_action": {
    "type": "apoli:selector_action", "selector": "@e[tag=zy.m,distance=..64]",
    "bientity_action": {"type": "apoli:target_action", "action": seq(
        flag({"type": "apoli:invisible"}, "zy.xinv"),
        flag({"type": "apoli:power_type", "power_type": "apoli:invulnerability"}, "zy.xfp"))}}})
jd(os.path.join(P, "multi", "see.json"), {"type": "apoli:see_invisible", "hidden": True, "source": "any", "opacity": 0.55,
    "bientity_condition": {"type": "apoli:target_condition", "condition": {"type": "apoli:has_command_tag", "command_tag": "zy.revd"}}})
def glide_v(z): return {"type": "apoli:add_velocity", "reference": "rotation", "x": 0, "y": 0, "z": z}
jd(os.path.join(P, "multi", "glide.json"), {"type": "apoli:action_over_time", "hidden": True, "interval": 5,
    "condition": AND(score("zy.gld", ">=", 1), score("zy.mgp", ">=", 1)),
    "entity_action": {"type": "apoli:if_else", "condition": score("zy.mgp", ">=", 200), "if_action": glide_v(0.05),
                      "else_action": {"type": "apoli:if_else", "condition": score("zy.mgp", ">=", 100), "if_action": glide_v(0.035),
                                      "else_action": glide_v(0.02)}}})
FN("multi/react/second", ["# as a ZyoN, every second: what other origins' powers change (zy:multi/scan flags zy.xinv / zy.xfp)",
                          "# teleporters (seen teleporting, or teleporting mobs) and lasting bearers: Anchor reach x2 (zy.far)",
                          "tag @e[tag=zy.owned,type=#zy:teleporters] add zy.far",
                          "tag @e[tag=zy.owned,tag=zy.xtp] add zy.far",
                          "# fire immunity (invulnerability power, fire-proof mob or Fire Resistance): Alteration never spreads its fire",
                          "tag @e[tag=zy.owned] remove zy.xfire",
                          "tag @e[tag=zy.owned,tag=zy.xfp] add zy.xfire",
                          "tag @e[tag=zy.owned,type=#zy:fireproof] add zy.xfire",
                          "execute as @e[tag=zy.owned,tag=!zy.xfire] if data entity @s active_effects[{id:\"minecraft:fire_resistance\"}] run tag @s add zy.xfire",
                          "# gliders (elytra or flight power): Momentum leaves their flight alone",
                          "tag @a[tag=zy.owned,nbt={FallFlying:1b}] add zy.glide",
                          "# invisible beings under Perception: revealed (glowing, every ZyoN sees through them)",
                          "execute as @e[tag=zy.mine,tag=zy.s5,tag=zy.xinv,tag=!zy.ghosted,tag=!zy.resist] at @s run function zy:multi/react/reveal",
                          "execute as @e[tag=zy.mine,tag=zy.s8,tag=zy.xinv,tag=!zy.ghosted,tag=!zy.resist] at @s run function zy:multi/react/reveal"])
FN("multi/react/reveal", ["effect give @s minecraft:glowing 2 0 true", "tag @s add zy.revd", "scoreboard players set @s zy.rvt 3",
                          "particle minecraft:end_rod ~ ~1 ~ 0.3 0.6 0.3 0.02 3 force"])
FN("multi/react/tp", ["# as a sealed player, every tick: a jump of 12+ blocks in one tick = teleport (any origin, pearls too)",
                      "execute store result score #x zy.tmp run data get entity @s Pos[0]",
                      "execute store result score #y zy.tmp run data get entity @s Pos[1]",
                      "execute store result score #z zy.tmp run data get entity @s Pos[2]",
                      "execute if score @s zy.tpk matches 1 run function zy:multi/react/tp_cmp",
                      "scoreboard players operation @s zy.tpx = #x zy.tmp",
                      "scoreboard players operation @s zy.tpy = #y zy.tmp",
                      "scoreboard players operation @s zy.tpz = #z zy.tmp",
                      "scoreboard players set @s zy.tpk 1"])
FN("multi/react/tp_cmp", ["scoreboard players operation #dx zy.tmp = #x zy.tmp", "scoreboard players operation #dx zy.tmp -= @s zy.tpx",
                          "execute if score #dx zy.tmp matches ..-1 run scoreboard players operation #dx zy.tmp *= #m1 zy.tmp",
                          "scoreboard players operation #dy zy.tmp = #y zy.tmp", "scoreboard players operation #dy zy.tmp -= @s zy.tpy",
                          "execute if score #dy zy.tmp matches ..-1 run scoreboard players operation #dy zy.tmp *= #m1 zy.tmp",
                          "scoreboard players operation #dz zy.tmp = #z zy.tmp", "scoreboard players operation #dz zy.tmp -= @s zy.tpz",
                          "execute if score #dz zy.tmp matches ..-1 run scoreboard players operation #dz zy.tmp *= #m1 zy.tmp",
                          "scoreboard players operation #dx zy.tmp += #dy zy.tmp", "scoreboard players operation #dx zy.tmp += #dz zy.tmp",
                          "execute if score #dx zy.tmp matches 12.. run tag @s add zy.xtp",
                          "execute if score #dx zy.tmp matches 12.. run scoreboard players set @s zy.tpt 600"])
FN("multi/react/far", ["# Anchor bearers marked zy.far join the network from twice the range",
                       "$execute as @e[tag=zy.owned,tag=zy.s7,tag=zy.far,tag=!zy.live] at @s if entity @e[tag=zy.live,distance=..$(rx)] run function zy:network/join"])
before("network/links.mcfunction", "execute as @e[tag=zy.owned,tag=!zy.live,tag=!zy.dormant] at @s run function zy:network/sleep",
       ["execute store result storage zy:m r.rx int 2 run scoreboard players get @s zy.range", "function zy:multi/react/far with storage zy:m r"],
       "zy:multi/react/far")
s = rd("type/alteration/second.mcfunction")
if "tag=!zy.xfire" not in s:
    s = s.replace("tag=!zy.lit,predicate=zy:on_fire", "tag=!zy.lit,tag=!zy.xfire,predicate=zy:on_fire", 1)
    s = s.replace("type=!player,predicate=!zy:on_fire", "type=!player,tag=!zy.xfire,predicate=!zy:on_fire", 1)
    assert s.count("zy.xfire") == 2; wr("type/alteration/second.mcfunction", s)
before("type/momentum/take.mcfunction", "execute if entity @s[tag=zy.resist] run scoreboard players set #x zy.tmp 0",
       ["execute if entity @s[tag=zy.glide] run scoreboard players set #x zy.tmp 0"], "tag=zy.glide")
s = rd("type/momentum/pull.mcfunction")
if "tag=zy.glide" not in s:
    ls_ = s.split("\n"); ls_.insert(1, "execute if entity @s[tag=zy.glide] run return 0"); wr("type/momentum/pull.mcfunction", "\n".join(ls_))
append("type/anchor/swap.mcfunction", ["scoreboard players reset @s zy.tpk", "scoreboard players reset @e[tag=zy.ancB] zy.tpk"], "zy.tpk")
append("type/anchor/release.mcfunction", ["scoreboard players reset @s zy.tpk"], "zy.tpk")
append("seal/clear.mcfunction", ["scoreboard players reset @s zy.tpk", "tag @s remove zy.far", "tag @s remove zy.glide"], "zy.tpk")
after("core/half.mcfunction", "tag @e[tag=zy.owned,tag=zy.mq4] remove zy.mq4",
      ["execute store result score @s zy.gld if entity @s[nbt={FallFlying:1b}]"], "zy.gld")

# ================================================================== 6. the Drift, server boss (2+ ZyoN online)
L("zy.mp.boss.name", "The Drift", "La Dérive")
L("zy.mp.boss.rise", "◆ The Drift has taken shape and is feeding on the ZyoN networks. Beat it together (it shrugs off blows unless two fighters hit it within 10 s).",
  "◆ La Dérive a pris forme et se nourrit des réseaux ZyoN. Abattez-la ensemble (elle encaisse tout tant que deux combattants ne la frappent pas en 10 s).")
L("zy.mp.boss.won", "◆ The Drift has fallen. Fighters: ", "◆ La Dérive est tombée. Combattants : ")
L("zy.mp.boss.gone", "◆ The Drift faded away: the stolen seals come back empty.", "◆ La Dérive s'est dissipée : les sceaux volés reviennent vides.")
jd(os.path.join(D, "advancement", "multi", "drift_hit.json"), {"criteria": {"hit": {"trigger": "minecraft:player_hurt_entity",
    "conditions": {"entity": {"nbt": "{Tags:[\"zy.dboss\"]}"}}}}, "rewards": {"function": "zy:multi/boss/hit"}})
jd(os.path.join(D, "advancement", "multi", "drift_kill.json"), {"criteria": {"kill": {"trigger": "minecraft:player_killed_entity",
    "conditions": {"entity": {"nbt": "{Tags:[\"zy.dboss\"]}"}}}}, "rewards": {"function": "zy:multi/boss/won"}})
BOSS = "@e[type=minecraft:vex,tag=zy.dboss,limit=1]"
FN("multi/boss/can", ["# a Drift event rolled (ev/start): becomes the server boss when 2+ ZyoN are online and none is out",
                      "execute if score #boss zy.ct matches 1 run return 0",
                      "execute if score #bcd zy.ct matches 1.. run return 0",
                      "execute store result score #nz zy.tmp if entity @a[tag=zy.z]",
                      "execute if score #nz zy.tmp matches ..1 run return 0",
                      "return 1"])
NAME_JSON = json.dumps(T("zy.mp.boss.name", "#a569f0", bold=True), ensure_ascii=False)
FN("multi/boss/spawn", ["# at a ZyoN: the Drift takes shape (health 60 + 40 per ZyoN online, max 400)",
                        "scoreboard players set #boss zy.ct 1", "scoreboard players set #bst zy.ct 0", "scoreboard players set #bfar zy.ct 0",
                        "scoreboard players set #bmiss zy.ct 0", "scoreboard players set #bcd zy.ct 1800",
                        "tag @a remove zy.bfight", "scoreboard players reset * zy.bft",
                        "execute store result score #nz zy.tmp if entity @a[tag=zy.z]",
                        "scoreboard players set #bhp zy.ct 40", "scoreboard players operation #bhp zy.ct *= #nz zy.tmp",
                        "scoreboard players add #bhp zy.ct 60",
                        "execute if score #bhp zy.ct matches 401.. run scoreboard players set #bhp zy.ct 400",
                        "execute store result storage zy:m boss.hp int 1 run scoreboard players get #bhp zy.ct",
                        "execute positioned ~ ~3 ~ run function zy:multi/boss/summon with storage zy:m boss",
                        "execute positioned ~ ~3 ~ run particle minecraft:reverse_portal ~ ~ ~ 1 1.5 1 0.3 200 force",
                        "execute as @a[tag=zy.z,distance=..64] run function zy:multi/boss/steal",
                        "execute as @a[tag=zy.z] at @s run function zy:multi/boss/rise_msg"])
FN("multi/boss/summon", [
    "$summon minecraft:vex ~ ~ ~ {Tags:[\"zy.dboss\"],PersistenceRequired:1b,Glowing:1b,CustomNameVisible:1b,CustomName:'" + NAME_JSON +
    "',Health:$(hp).0f,attributes:[{id:\"minecraft:generic.max_health\",base:$(hp).0d},{id:\"minecraft:generic.scale\",base:2.0d},{id:\"minecraft:generic.attack_damage\",base:6.0d}]}",
    "team join zy.drift @e[type=minecraft:vex,tag=zy.dboss]",
    "bossbar remove zy:drift",
    "bossbar add zy:drift " + NAME_JSON,
    "bossbar set zy:drift color purple", "bossbar set zy:drift style notched_10",
    "$bossbar set zy:drift max $(hp)", "$bossbar set zy:drift value $(hp)"])
FN("multi/boss/rise_msg", msg(150, t=80) + ["playsound zy:alert.drift player @s ~ ~ ~ 1 0.6",
                                            f'tellraw @s ["", {TJ("zy.mp.boss.rise", "#a569f0")}]'])
FN("multi/boss/steal", ["# as a ZyoN: the Drift tears one random seal off your network (3 at most), -1 slot until it falls",
                        "execute if score @s zy.stol matches 3.. run return 0",
                        "scoreboard players operation #sz zy.tmp = @s zy.id",
                        "tag @s add zy.stme",
                        "execute as @e[tag=zy.m,tag=!zy.stme] if score @s zy.owner = #sz zy.tmp run tag @s add zy.stc",
                        "tag @s remove zy.stme",
                        "tag @e[tag=zy.stc,sort=random,limit=1] add zy.stl",
                        "tag @e[tag=zy.stc] remove zy.stc",
                        "execute unless entity @e[tag=zy.stl,limit=1] run return 0",
                        "execute at @e[tag=zy.stl,limit=1] run particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.8 0.4 0.3 60 force",
                        "execute at @e[tag=zy.stl,limit=1] run playsound zy:net.down player @a ~ ~ ~ 1 0.5",
                        "execute as @e[tag=zy.stl] run function zy:seal/clear",
                        "tag @e[tag=zy.stl] remove zy.stl",
                        "scoreboard players add @s zy.stol 1",
                        "function zy:core/stats"] + msg(151, t=60))
FN("multi/boss/cap", ["# core/stats: slots stolen by the Drift", "scoreboard players operation @s zy.cap -= @s zy.stol",
                      "execute if score @s zy.cap matches ..0 run scoreboard players set @s zy.cap 1"])
append("core/stats.mcfunction", ["execute if score @s zy.stol matches 1.. run function zy:multi/boss/cap"], "zy:multi/boss/cap")
FN("multi/boss/second", ["# once per second while the Drift is out",
                         f"execute unless entity {BOSS} run return run function zy:multi/boss/missing",
                         "scoreboard players set #bmiss zy.ct 0",
                         f"execute store result bossbar zy:drift value run data get entity {BOSS} Health",
                         f"execute at {BOSS} run bossbar set zy:drift players @a[distance=..96]",
                         f"execute at {BOSS} run particle minecraft:reverse_portal ~ ~1.5 ~ 0.6 0.9 0.6 0.05 20 force",
                         "# beaten together only: Resistance IV unless 2+ players hit it in the last 10 s",
                         "scoreboard players remove @a[scores={zy.bft=1..}] zy.bft 1",
                         "execute store result score #nf zy.tmp if entity @a[scores={zy.bft=1..}]",
                         "execute if score #nf zy.tmp matches ..1 run effect give @e[type=minecraft:vex,tag=zy.dboss] minecraft:resistance 2 3 true",
                         "execute if score #nf zy.tmp matches 2.. run effect clear @e[type=minecraft:vex,tag=zy.dboss] minecraft:resistance",
                         "scoreboard players add #bst zy.ct 1",
                         "execute if score #bst zy.ct matches 30.. run function zy:multi/boss/wave",
                         f"execute at {BOSS} if entity @a[tag=zy.z,distance=..96] run scoreboard players set #bfar zy.ct 0",
                         f"execute at {BOSS} unless entity @a[tag=zy.z,distance=..96] run scoreboard players add #bfar zy.ct 1",
                         "execute if score #bfar zy.ct matches 60.. run function zy:multi/boss/escape"])
FN("multi/boss/wave", ["scoreboard players set #bst zy.ct 0",
                       f"execute at {BOSS} as @a[tag=zy.z,distance=..32,sort=random,limit=1] run function zy:multi/boss/steal",
                       f"execute at {BOSS} run playsound zy:alert.drift hostile @a ~ ~ ~ 1.5 0.6"])
FN("multi/boss/missing", ["scoreboard players add #bmiss zy.ct 1",
                          "execute if score #bmiss zy.ct matches 10.. run function zy:multi/boss/escape"])
FN("multi/boss/escape", ["scoreboard players set #boss zy.ct 0",
                         "kill @e[type=minecraft:vex,tag=zy.dboss]",
                         "bossbar remove zy:drift",
                         "scoreboard players reset * zy.stol", "scoreboard players reset * zy.bft",
                         "tag @a remove zy.bfight",
                         "execute as @a[tag=zy.z] run function zy:core/stats",
                         "execute as @a[tag=zy.z] run function zy:multi/boss/gone_msg"])
FN("multi/boss/gone_msg", msg(153, t=60) + [f'tellraw @s ["", {TJ("zy.mp.boss.gone", "gray")}]'])
FN("multi/boss/hit", ["advancement revoke @s only zy:multi/drift_hit", "scoreboard players set @s zy.bft 10", "tag @s add zy.bfight"])
FN("multi/boss/won", ["# as the player who landed the killing blow",
                      "advancement revoke @s only zy:multi/drift_kill",
                      "execute unless score #boss zy.ct matches 1 run return 0",
                      "scoreboard players set #boss zy.ct 0",
                      "bossbar remove zy:drift",
                      "tag @s add zy.bfight",
                      f'tellraw @a ["", {TJ("zy.mp.boss.won", "#a569f0")}, {{"selector": "@a[tag=zy.bfight]", "color": "white"}}]',
                      "execute as @a[tag=zy.bfight] at @s run function zy:multi/boss/reward",
                      "scoreboard players reset * zy.stol", "scoreboard players reset * zy.bft",
                      "tag @a remove zy.bfight",
                      "execute as @a[tag=zy.z] run function zy:core/stats"])
FN("multi/boss/reward", ["# ZyoN: 600 Resonance + 400 per seal it had stolen from you, Sync +30. Others: experience",
                         "execute unless entity @s[tag=zy.z] run return run xp add @s 200 points",
                         "scoreboard players set #k zy.tmp 400",
                         "scoreboard players operation #rw zy.tmp = @s zy.stol",
                         "scoreboard players operation #rw zy.tmp *= #k zy.tmp",
                         "scoreboard players add #rw zy.tmp 600",
                         "scoreboard players operation @s zy.res += #rw zy.tmp",
                         "scoreboard players add @s zy.sync 30"] + msg(152, t=60) + ["playsound zy:ui.reward player @s ~ ~ ~ 1 0.9"])
FN("admin/drift_start", ["# op (debug): the Drift takes shape here, whatever the number of ZyoN", "execute at @s run function zy:multi/boss/spawn"])
FN("admin/drift_end", ["# op: the Drift vanishes, stolen slots come back", "function zy:multi/boss/escape"])
s = rd("ev/start.mcfunction")
if "zy:multi/boss/can" not in s:
    old = "execute if score #k zy.tmp matches 2 as @e[tag=zy.evnew] run function zy:ev/drift_begin"
    assert old in s
    s = s.replace(old, "execute if score #k zy.tmp matches 2 if function zy:multi/boss/can run scoreboard players set #k zy.tmp 9\n" + old +
                  "\nexecute if score #k zy.tmp matches 9 run function zy:multi/boss/spawn", 1)
    wr("ev/start.mcfunction", s)
after("seal/place_check.mcfunction", "execute if entity @e[tag=zy.tgt,type=#zy:inert] run return run function zy:msg/not_living",
      ["execute if entity @e[tag=zy.tgt,tag=zy.dboss] run return run function zy:msg/not_living"], "zy.dboss")

# ================================================================== 7. Emitter profiles
CH = ["i0", "i1", "o1", "i3", "o3", "i4", "o4", "o5", "i6"]
DEF = {1: [2, 4, 1, 0, 1, 1, 4, 0, 1],      # Support: your bearers spread their wounds, take little, receive effects
       2: [3, 1, 4, 4, 4, 4, 4, 4, 2],      # Control: they take the wounds, give their speed, get pulled hard
       3: [4, 2, 2, 4, 2, 2, 1, 4, 4]}      # Siphon: everything flows to you
PNAME = {1: ("Support", "Soutien"), 2: ("Control", "Contrôle"), 3: ("Siphon", "Siphon")}
for p_, (e_, f_) in PNAME.items(): L(f"zy.mp.prof.{p_}", e_, f_)
L("zy.mp.prof.off", "Off", "Aucun")
L("zy.mp.prof.save", "Save the last tuned bearer", "Enregistrer le dernier porteur réglé")
L("zy.mp.prof.share", "Send to my partner", "Envoyer au partenaire")
FN("multi/prof/init", ["# factory doses the first time"] +
   [f"execute unless score @s zy.pf{p}{c} matches 0.. run scoreboard players set @s zy.pf{p}{c} {DEF[p][c]}" for p in (1, 2, 3) for c in range(9)])
FN("multi/prof/load", ["# #sp = slot -> #c0..#c8"] +
   [f"execute if score #sp zy.tmp matches {p} run scoreboard players operation #c{c} zy.tmp = @s zy.pf{p}{c}" for p in (1, 2, 3) for c in range(9)])
FN("multi/prof/store", ["# #c0..#c8 -> slot #sp"] +
   [f"execute if score #sp zy.tmp matches {p} run scoreboard players operation @s zy.pf{p}{c} = #c{c} zy.tmp" for p in (1, 2, 3) for c in range(9)])
FN("multi/prof/set", ["# as a bearer: every gauge from #c0..#c8"] + [f"scoreboard players operation @s zy.{ch} = #c{c} zy.tmp" for c, ch in enumerate(CH)])
FN("multi/prof/grab", ["# as the last tuned bearer: the gauges of the seals it carries -> #c*"] +
   [f"execute if entity @s[tag=zy.{t}] run scoreboard players operation #c{c} zy.tmp = @s zy.{ch}"
    for c, ch, ts in [(0, "i0", ["s0"]), (1, "i1", ["s1"]), (2, "o1", ["s1"]), (3, "i3", ["s3"]), (4, "o3", ["s3"]),
                      (5, "i4", ["s4"]), (6, "o4", ["s4"]), (7, "o5", ["s5", "s8"]), (8, "i6", ["s6"])] for t in ts])
FN("multi/prof/apply_all", ["function zy:multi/prof/init", "scoreboard players operation #sp zy.tmp = @s zy.prof", "function zy:multi/prof/load",
                            "scoreboard players operation #ao zy.tmp = @s zy.id",
                            "execute as @e[tag=zy.m] if score @s zy.owner = #ao zy.tmp run function zy:multi/prof/set"])
for p_ in (1, 2, 3):
    FN(f"multi/prof/use{p_}", [f"scoreboard players set @s zy.prof {p_}", "function zy:multi/prof/apply_all"] + msg(159 + p_) +
       ["execute at @s run playsound zy:ui.switch player @s ~ ~ ~ 0.6 1.3"])
FN("multi/prof/off", ["scoreboard players set @s zy.prof 0"] + msg(163) + ["execute at @s run playsound zy:ui.switch player @s ~ ~ ~ 0.6 0.9"])
FN("multi/prof/cycle", ["# Emitter in the main hand, aimed at nothing, right-click: next profile",
                        "execute if score @s zy.prof matches 3.. run return run function zy:multi/prof/use1",
                        "execute if score @s zy.prof matches 2 run return run function zy:multi/prof/use3",
                        "execute if score @s zy.prof matches 1 run return run function zy:multi/prof/use2",
                        "function zy:multi/prof/use1"])
FN("multi/prof/save", ["execute unless score @s zy.prof matches 1.. run return run function zy:multi/prof/msg_none",
                       "function zy:multi/prof/init", "scoreboard players operation #sp zy.tmp = @s zy.prof", "function zy:multi/prof/load",
                       "scoreboard players operation #su zy.tmp = @s zy.lpu", "scoreboard players set #sv zy.tmp 0",
                       "execute as @e[tag=zy.m] if score @s zy.uid = #su zy.tmp run scoreboard players set #sv zy.tmp 1",
                       "execute if score #sv zy.tmp matches 0 run return run function zy:multi/prof/msg_noaim",
                       "execute as @e[tag=zy.m] if score @s zy.uid = #su zy.tmp run function zy:multi/prof/grab",
                       "function zy:multi/prof/store"] + msg(164) + ["execute at @s run playsound zy:net.confirm player @s ~ ~ ~ 0.6 1.5"])
FN("multi/prof/msg_none", msg(168) + ["execute at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6"])
FN("multi/prof/msg_noaim", msg(169) + ["execute at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6"])
FN("multi/prof/share", ["execute unless score @s zy.prof matches 1.. run return run function zy:multi/prof/msg_none",
                        "execute unless score @s zy.mate matches 1.. run return run function zy:multi/prof/msg_nomate",
                        "function zy:multi/prof/init", "scoreboard players operation #sp zy.tmp = @s zy.prof", "function zy:multi/prof/load",
                        "scoreboard players operation #mp zy.tmp = @s zy.mate",
                        "execute as @a[tag=zy.z] if score @s zy.pid = #mp zy.tmp run function zy:multi/prof/receive"] +
   msg(165) + ["execute at @s run playsound zy:net.confirm player @s ~ ~ ~ 0.6 1.5"])
FN("multi/prof/msg_nomate", msg(167) + ["execute at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6"])
FN("multi/prof/receive", ["function zy:multi/prof/init", "function zy:multi/prof/store"] + msg(166) +
   ["execute at @s run playsound zy:net.up player @s ~ ~ ~ 0.6 1.4"])
append("seal/apply.mcfunction", ["# active Emitter profile (zy_multi.py)",
                                 "execute if score @a[tag=zy.cur,limit=1] zy.prof matches 1.. as @a[tag=zy.cur,limit=1] run function zy:multi/prof/fresh",
                                 "execute if score @a[tag=zy.cur,limit=1] zy.prof matches 1.. run function zy:multi/prof/set"], "zy:multi/prof/set")
FN("multi/prof/fresh", ["function zy:multi/prof/init", "scoreboard players operation #sp zy.tmp = @s zy.prof", "function zy:multi/prof/load"])
patch("tune/click.mcfunction", "execute unless score @s zy.lcard matches 1.. run return 0",
      "execute if score @s zy.lcard matches 2 run return run function zy:multi/prof/cycle\nexecute unless score @s zy.lcard matches 1.. run return 0",
      marker="zy:multi/prof/cycle")

# ================================================================== link/aim: partner / hack targets
patch("link/step.mcfunction", "@e[tag=zy.owned,tag=!zy.cur,dx=0,dy=0,dz=0", "@e[tag=zy.tun,tag=!zy.cur,dx=0,dy=0,dz=0")
s = rd("link/aim.mcfunction")
if "zy:multi/team/tun" not in s:
    s = s.replace("tag @e[tag=zy.lsel] remove zy.lsel\n",
                  "tag @e[tag=zy.lsel] remove zy.lsel\nscoreboard players operation #hkp zy.tmp = @s zy.hkp\nscoreboard players set @s zy.hkp 0\n", 1)
    s = s.replace("execute if score @s zy.tmode matches 0 run return run function zy:tune/push\n",
                  "execute if score @s zy.tmode matches 0 run return run function zy:tune/push\nfunction zy:multi/team/tun\n", 1)
    s = s.replace("execute unless entity @e[tag=zy.lsel,limit=1] run return run function zy:link/net\n",
                  "execute unless entity @e[tag=zy.lsel,limit=1] run return run function zy:link/net\n"
                  "execute if entity @e[tag=zy.lsel,tag=zy.tunx,limit=1] run return run function zy:multi/hack/aim\n", 1)
    mate = ["# partner's bearer: its gauges yes, your own network-wide options (Life, Relay, Alteration, Anchor) no",
            "execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] if score @s zy.lct matches 1..2 run scoreboard players remove @s zy.tch 4",
            "execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] if score @s zy.lct matches 4 run scoreboard players remove @s zy.tch 4",
            "execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] if score @s zy.lct matches 7 run scoreboard players remove @s zy.tch 4",
            "execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[0.4,0.9,0.45],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 3 force @s"]
    s = s.replace("scoreboard players set @s zy.lop 0\n", "\n".join(mate) + "\nscoreboard players set @s zy.lop 0\n", 1)
    assert s.count("zy:multi") == 2 and "zy.tunm" in s and "#hkp" in s
    wr("link/aim.mcfunction", s)
patch("seal/place_check.mcfunction",
      "execute as @e[tag=zy.tgt,tag=zy.m,limit=1] unless score @s zy.owner = #o zy.tmp run return run function zy:msg/foreign",
      "execute as @e[tag=zy.tgt,tag=zy.m,limit=1] unless score @s zy.owner = #o zy.tmp run return run function zy:multi/team/interfere")

# ================================================================== hooks: tick / second / contracts
after("tick.mcfunction", "execute as @a[scores={zy.ok=..-1}] run function zy:pact/neg",
      ["execute as @a[tag=zy.deny] run function zy:slots/deny_tick", "execute as @a[tag=zy.m] run function zy:multi/react/tp"], "zy:slots/deny_tick")
append("global_second.mcfunction", ["function zy:multi/global"], "zy:multi/global")
append("core/second.mcfunction", ["function zy:multi/second"], "zy:multi/second")
FN("multi/global", ["# ZyoN multiplayer, once per second (zy_multi.py)",
                    "function zy:multi/team/pairs",
                    "execute store result score #day zy.ct run time query day",
                    "execute unless score #day zy.ct = #cday zy.ct run function zy:multi/ct/new",
                    "scoreboard players remove @e[scores={zy.tpt=1..}] zy.tpt 1",
                    "tag @e[tag=zy.xtp,scores={zy.tpt=..0}] remove zy.xtp",
                    "scoreboard players remove @e[scores={zy.rvt=1..}] zy.rvt 1",
                    "tag @e[tag=zy.revd,scores={zy.rvt=..0}] remove zy.revd",
                    "execute if score #bcd zy.ct matches 1.. run scoreboard players remove #bcd zy.ct 1",
                    "execute if score #boss zy.ct matches 1 run function zy:multi/boss/second"])
FN("multi/second", ["# as a ZyoN, every second (core/second: zy.cur, zy.owned / zy.mine set)",
                    "scoreboard players add @s zy.prof 0",
                    "tag @e[tag=zy.owned] remove zy.far", "tag @e[tag=zy.owned] remove zy.glide",
                    "function zy:multi/react/second",
                    "execute as @a[tag=zy.owned,tag=!zy.z] if score @s zy.lbo = @a[tag=zy.cur,limit=1] zy.pid run function zy:multi/bond/tick",
                    "execute if score @s zy.mate matches 1.. run function zy:multi/team/share",
                    "function zy:multi/ct/second"])
after("type/siphon/second.mcfunction", "scoreboard players operation @s zy.given += #g zy.tmp",
      ["execute if score #ctype zy.ct matches 2 run scoreboard players operation @a[tag=zy.cur,limit=1] zy.ctp += #g zy.tmp"], "zy.ctp")
for ev in ("spike_ok", "drift_ok", "echo_ok", "intr_ok", "casc_ok"):
    append(f"ev/{ev}.mcfunction", ["execute if score #ctype zy.ct matches 3 run scoreboard players add @a[tag=zy.cur,limit=1] zy.ctp 1"], "zy.ctp")

# ================================================================== trigger zy.cfg / console / help
L("zy.cfg.k12", "▸ Emitter in hand, aimed at nothing, right-click: next profile (Support → Control → Siphon)",
  "▸ Émetteur en main, visée dans le vide, clic droit : profil suivant (Soutien → Contrôle → Siphon)")
L("zy.cfg.k13", "▸ Team console: /trigger zy.cfg set 7 · contract of the day: /trigger zy.cfg set 6",
  "▸ Console d'équipe : /trigger zy.cfg set 7 · contrat du jour : /trigger zy.cfg set 6")
# zy_beta4 strips every line of cfg/run that mentions zy.mpage or zy:menu/open: rebuild ours each run
CFG = ["execute if score @s zy.cfg matches 6 run function zy:multi/ct/status",
       "execute if score @s zy.cfg matches 7 run scoreboard players set @s zy.mpage 4",
       "execute if score @s zy.cfg matches 7 run function zy:menu/open"] + \
      [f"execute if score @s zy.cfg matches {n} run function zy:multi/prof/{f_}"
       for n, f_ in ((20, "off"), (21, "use1"), (22, "use2"), (23, "use3"), (24, "save"), (25, "share"))]
s = rd("cfg/run.mcfunction")
s = "\n".join(l for l in s.rstrip("\n").split("\n") if l not in CFG) + "\n"
s = s.replace("scoreboard players set @s zy.cfg 0\n", "\n".join(CFG) + "\nscoreboard players set @s zy.cfg 0\n", 1)
wr("cfg/run.mcfunction", s)
h = rd("cfg/help.mcfunction")
if "zy.cfg.k12" not in h:
    h = h.rstrip("\n"); assert h.endswith("]")
    h = h[:-1] + ', "\\n", ' + TJ("zy.cfg.k12", "gray") + ', "\\n", ' + TJ("zy.cfg.k13", "gray") + "]\n"
    wr("cfg/help.mcfunction", h)
L("zy.menu.tab.team", "Team", "Équipe")
L("zy.mp.menu.title", "━━ EMITTER PROFILES ━━", "━━ PROFILS DE L'ÉMETTEUR ━━")
L("zy.mp.menu.hint", "A profile sets every gauge of your bearers at once, and of each new seal. Save = the doses of the last bearer you tuned. Emitter aimed at nothing + right-click = next profile.",
  "Un profil règle d'un coup toutes les jauges de tes porteurs, et de chaque nouveau sceau. Enregistrer = les dosages du dernier porteur réglé. Émetteur visé dans le vide + clic droit = profil suivant.")
L("zy.mp.menu.mate_on", "Pact partner online: shared Flux, each tunes the other's seals at the Emitter.",
  "Partenaire de pacte en ligne : Flux partagé, chacun règle les sceaux de l'autre à l'Émetteur.")
L("zy.mp.menu.mate_off", "No ZyoN partner: seal another ZyoN with their consent to pair up.",
  "Aucun partenaire ZyoN : scelle un autre ZyoN avec son accord pour faire équipe.")
L("zy.mp.menu.more", "Contract of the day: /trigger zy.cfg set 6. PvP mode: aim at a rival's bearer with the Emitter and stay crouched to hack it.",
  "Contrat du jour : /trigger zy.cfg set 6. Mode PvP : vise le porteur d'un rival à l'Émetteur et reste accroupi pour le pirater.")
mp_ = os.path.join(P, "menu.json"); m = jl(mp_)
els = [e for e in m["elements"] if "zy.mp." not in json.dumps(e) and "zy.menu.tab.team" not in json.dumps(e)]
TABX = {"zy.menu.tab.keys": 6, "zy.menu.tab.hud": 64, "zy.menu.tab.net": 122}
for e in els:
    t = e.get("text"); k = t.get("translate") if isinstance(t, dict) else None
    if k in TABX: e["x"], e["width"] = TABX[k], 56
    if k == "zy.menu.close": e["x"], e["width"] = 240, 72
    if k == "zy.menu.hud_toggle": e["condition"] = AND(score("zy.mpage", ">=", 2), score("zy.mpage", "<=", 3))
    if e.get("type") == "apoli:text" and json.dumps(e.get("condition")) == json.dumps(score("zy.mpage", "==", 1)) and "zy.cfg.k12" not in json.dumps(e):
        e["text"] = list(e["text"]) + ["\n", T("zy.cfg.k12", "gray"), "\n", T("zy.cfg.k13", "gray")]
def pg4(*c): return AND(score("zy.mpage", "==", 4), *c)
new = [{"type": "apoli:button", "text": T("zy.menu.tab.team"), "x": 180, "y": 6, "width": 56, "height": 18,
        "text_color": "#A0E8FF", "hover_text_color": "#FFFFFF", "press_condition": score("zy.mpage", "!=", 4),
        "action_on_press": seq(cmd("scoreboard players set @s zy.mpage 4"), cmd("playsound zy:ui.blip player @s ~ ~ ~ 0.5 1.4"))},
       {"type": "apoli:text", "text": T("zy.mp.menu.title", "aqua", bold=True), "x": 10, "y": 30, "width": 300, "condition": pg4()},
       {"type": "apoli:text", "text": T("zy.mp.menu.hint", "gray"), "x": 10, "y": 44, "width": 300, "scale": 0.8, "condition": pg4()}]
for i, p_ in enumerate((1, 2, 3)):
    x = 10 + i * 76
    new.append({"type": "apoli:button", "text": ["▶ ", T(f"zy.mp.prof.{p_}")], "x": x, "y": 84, "width": 72, "height": 18,
                "text_color": "#FFC040", "hover_text_color": "#FFFFFF", "condition": pg4(score("zy.prof", "==", p_)),
                "action_on_press": cmd(f"function zy:multi/prof/use{p_}")})
    new.append({"type": "apoli:button", "text": T(f"zy.mp.prof.{p_}"), "x": x, "y": 84, "width": 72, "height": 18,
                "text_color": "#A0E8FF", "hover_text_color": "#FFFFFF", "condition": pg4(score("zy.prof", "==", p_, inv=True)),
                "action_on_press": cmd(f"function zy:multi/prof/use{p_}")})
new += [{"type": "apoli:button", "text": T("zy.mp.prof.off"), "x": 238, "y": 84, "width": 72, "height": 18,
         "text_color": "#A8A8C0", "hover_text_color": "#FFFFFF", "condition": pg4(), "action_on_press": cmd("function zy:multi/prof/off")},
        {"type": "apoli:button", "text": T("zy.mp.prof.save"), "x": 10, "y": 108, "width": 148, "height": 18,
         "text_color": "#60DC60", "hover_text_color": "#FFFFFF", "condition": pg4(), "action_on_press": cmd("function zy:multi/prof/save")},
        {"type": "apoli:button", "text": T("zy.mp.prof.share"), "x": 162, "y": 108, "width": 148, "height": 18,
         "text_color": "#C896FF", "hover_text_color": "#FFFFFF", "condition": pg4(), "press_condition": score("zy.mate", ">=", 1),
         "action_on_press": cmd("function zy:multi/prof/share")},
        {"type": "apoli:text", "text": T("zy.mp.menu.mate_on", "#60dc60"), "x": 10, "y": 136, "width": 300, "scale": 0.85,
         "condition": pg4(score("zy.mate", ">=", 1))},
        {"type": "apoli:text", "text": T("zy.mp.menu.mate_off", "#a8a8c0"), "x": 10, "y": 136, "width": 300, "scale": 0.85,
         "condition": pg4(score("zy.mate", ">=", 1, inv=True))},
        {"type": "apoli:text", "text": T("zy.mp.menu.more", "dark_aqua"), "x": 10, "y": 160, "width": 300, "scale": 0.8, "condition": pg4()}]
m["elements"] = els + new
jd(mp_, m)

# ================================================================== admin help
L("zy.mp.admin.help", "━━ ZYON · ADMIN ━━", "━━ ZYON · ADMIN ━━")
ADM = [("zy:admin/slots {n:3}", "limit of ZyoN places (0 = none)", "nombre de places de ZyoN (0 = illimité)"),
       ("zy:admin/slots_list", "places held and holders", "places prises et titulaires"),
       ("zy:admin/slot_free {name:\"Player\"}", "free an absent player's place", "libérer la place d'un joueur absent"),
       ("zy:admin/slots_reset", "recount places from the ZyoN online", "recompter les places depuis les ZyoN en ligne"),
       ("zy:admin/pvp_on / pvp_off", "PvP mode (sealing without consent, hacking)", "mode PvP (scellage sans accord, piratage)"),
       ("zy:admin/contract_new", "draw a new contract of the day", "tirer un nouveau contrat du jour"),
       ("zy:admin/drift_start / drift_end", "summon / dismiss the Drift boss", "invoquer / renvoyer la Dérive")]
hl = [T("zy.mp.admin.help", "aqua", bold=True)]
for i, (c, e_, f_) in enumerate(ADM):
    L(f"zy.mp.admin.h{i}", e_, f_)
    hl += ["\n", {"text": "/function " + c.split(" / ")[0].split(" {")[0], "color": "aqua", "clickEvent": {"action": "suggest_command", "value": "/function " + c.split(" / ")[0]}},
           {"text": "  " + (c.split(" ", 1)[1] if " " in c else ""), "color": "dark_aqua"}, {"text": "  "}, T(f"zy.mp.admin.h{i}", "gray")]
FN("admin/help", ["# op: the ZyoN admin commands", "tellraw @s " + json.dumps([""] + hl, ensure_ascii=False)])

# ================================================================== origin power list
op = os.path.join(D, "origins", "zyon.json"); o = jl(op)
if "zy:slot" not in o["powers"]: o["powers"].insert(0, "zy:slot")
for x in ("zy:multi/scan", "zy:multi/see", "zy:multi/glide"):
    if x not in o["powers"]: o["powers"].append(x)
jd(op, o)

# ================================================================== Perception · Erase: the erased share one layer
# Erased beings see, hear, touch, hit and trade with each other; only the NOT erased keep the current effect.
# zy:erased already exempts "both erased" in every sub-power. What still split them was the team zy.ghost:
# sharing a team makes entities allies, and a mob never targets an ally (TargetingConditions / isAlliedTo),
# so an erased mob could not go for an erased player; nametagVisibility never also hid their names to each other.
# Apoli's invisibility hooks isInvisibleTo, so the team is not needed to hide names from the not erased: it goes.
gp = "type/perception/ghost.mcfunction"
wr(gp, "".join(l for l in rd(gp).splitlines(True) if "team join zy.ghost" not in l))
lp = "load.mcfunction"
GH = ["# erased beings share no team (a team made them allies: mobs never target allies); free the old members",
      "team add zy.ghost", "team remove zy.ghost"]
lls = [l for l in rd(lp).splitlines() if l not in GH and not l.startswith(("team add zy.ghost", "team modify zy.ghost"))]
W(lp, lls + GH)
# an erased being still sees ZyoN (they perceive the erased layer: zy:void), symmetric with the invisibility rule
ep = os.path.join(P, "erased.json"); e = jl(ep)
bc = e["blind"]["bientity_condition"]["conditions"]
NV = {"type": "apoli:target_condition", "condition": {"type": "apoli:power", "power": "zy:void"}, "inverted": True}
if NV not in bc: bc.append(NV)
jd(ep, e)

# ================================================================== write functions
for path, ls in F_.items(): W(path + ".mcfunction", ls)

# ================================================================== plate notes: text bar entries + plate widths
tp = os.path.join(P, "hud", "text.json"); tj = jl(tp)
bar = [a for a in tj["entity_action"]["actions"] if a.get("bar") == "top_center"][0]
def note_no(e):
    m_ = re.search(r'"objective": "zy\.note", "comparison": "==", "compare_to": (\d+)', json.dumps(e.get("condition", {})))
    return int(m_.group(1)) if m_ else None
bar["text"] = [e for e in bar["text"] if note_no(e) not in NOTES]
for n, (k, kind) in sorted(NOTES.items()):
    ic, col, _ = ICON[kind]
    bar["text"].append({"text": {"text": "", "extra": [{"text": ic, "font": "zy:notif", "color": col}, {"text": " ", "font": "zy:notif"},
                                                       {"translate": k, "fallback": EN[k], "color": col, "font": "zy:term"}]},
                        "condition": AND(score("zy.note", "==", n), score("zy.msg", ">=", 1))})
jd(tp, tj)
WID = jl(os.path.join(SP, "term_widths.json"))
def tw(s_): return sum(WID.get(c, 6) for c in re.sub(r"§.", "", s_))
lk = [l for l in rd("hud/plate_lookup.mcfunction").rstrip("\n").split("\n")
      if not any(f"zy.note matches {n} run" in l for n in NOTES)]
for n, (k, kind) in sorted(NOTES.items()):
    w = max(tw(EN[k]), tw(FR[k])) + 13
    lk.append(f"execute if score @s zy.note matches {n} run return run scoreboard players set #pw zy.tmp {ICON[kind][2] * 1000 + min(w, 999)}")
W("hud/plate_lookup.mcfunction", lk)

# ================================================================== lang (+ English fallbacks kept in step)
for fn, src in (("en_us.json", EN), ("fr_fr.json", FR)):
    p_ = os.path.join(LANG, fn); d_ = jl(p_); d_.update(src); jd(p_, d_)
print("multi applied:", len(F_), "functions,", len(NOTES), "notes,", len(EN), "texts")
