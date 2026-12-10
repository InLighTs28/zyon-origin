# ZyoN — Prints and non-linear progression (run AFTER zy_multi.py, before zy_check.py; re-runnable on the instance packs).
#  1. Seal Prints: Siphon and Life from the start; Relay, Momentum, Alteration, Perception, Transfusion and Anchor are
#     unlocked by their Print, in any order. Tiers still give the power (seals, range, Flux, upgrades). An upgrade that
#     belongs to one seal needs its tier AND its Print. Existing ZyoN keep the Prints their tier already gave.
#  2. More Resonance sources: first visits of structures / rare biomes, Life healing an ally, Transfusion support.
#     The Siphon wears out when it is farmed alone (-10 % of its Resonance per minute of continuous siphon, 60 % max),
#     and recovers when Resonance comes from anything else or after a minute without siphoning.
#  3. Augment tree in three branches (Support / Control / Siphon, like the Emitter profiles), the 15 nodes kept with their
#     flags zy.a0..a14, plus one keystone per branch (mutually exclusive). +1 point per Print and per explorer rank.
#     The tree is refunded once for everyone (zy.trv) so that nobody keeps a node under a parent it no longer has.
import json, os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
A = os.path.join(D, "advancement"); ST = os.path.join(D, "skill_trees")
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
def after(path, anchor, ls, marker):
    s = rd(path)
    if marker in s: return
    assert anchor in s, (path, anchor[:80]); wr(path, s.replace(anchor, anchor + "\n" + "\n".join(ls), 1))
def before(path, anchor, ls, marker):
    s = rd(path)
    if marker in s: return
    assert anchor in s, (path, anchor[:80]); wr(path, s.replace(anchor, "\n".join(ls) + "\n" + anchor, 1))
def append(path, ls, marker):
    s = rd(path)
    if marker in s: return
    wr(path, s.rstrip("\n") + "\n" + "\n".join(ls) + "\n")
def subline(path, old, new):
    """replace a whole line (idempotent: skipped when `new` is already there)"""
    s = rd(path)
    if new in s: return
    assert old in s, (path, old[:90]); wr(path, s.replace(old, new, 1))

ICON = {"alert": ("\ue302", "#ff5a5a", 0), "warn": ("\ue303", "#ffc040", 1), "info": ("\ue304", "#5ae6ff", 2),
        "net": ("\ue305", "#a569f0", 3), "ok": ("\ue306", "#60dc60", 4)}
NOTES = {}
def NOTE(n, key, kind, en, fr): L("zy.hud.note." + key, en, fr); NOTES[n] = ("zy.hud.note." + key, kind)
def msg(n, t=60): return [f"scoreboard players set @s zy.note {n}", f"scoreboard players set @s zy.msg {t}"]
F_ = {}
def FN(path, ls): F_[path] = ls

# ================================================================== the six Prints
# n = seal index (zy.sel / tag zy.sN), id, colour, icon, names, how to get it (hint), advancement text
PR = [(2, "relay", "#ff9628", "minecraft:repeater", "Relay", "Relais",
       "Have 2 bearers sealed at once, more than 10 blocks apart.", "Avoir 2 porteurs scellés en même temps, à plus de 10 blocs l'un de l'autre.",
       "Two points of light, far apart, and the signal still holds.", "Deux points de lumière, loin l'un de l'autre, et le signal tient."),
      (3, "momentum", "#409cff", "minecraft:feather", "Momentum", "Élan",
       "Travel fast for 15 s in a row (8+ blocks/s: elytra, horse, boat, minecart, sprint under Speed).",
       "Voyager vite 15 s d'affilée (8+ blocs/s : élytres, cheval, bateau, wagonnet, sprint sous Vitesse).",
       "The world blurs past. Your circuit learns what speed weighs.", "Le monde défile. Ton circuit apprend ce que pèse la vitesse."),
      (4, "alteration", "#60dc60", "minecraft:potion", "Alteration", "Altération",
       "Carry 3 different visible effects at once (potions, beacon, food...).",
       "Porter 3 effets visibles différents en même temps (potions, balise, nourriture...).",
       "Three chemistries in one body. You can tell them apart now.", "Trois chimies dans un même corps. Tu sais les distinguer, maintenant."),
      (5, "perception", "#dce4ff", "minecraft:spyglass", "Perception", "Perception",
       "Kill an invisible or erased being, or spend 60 s in total darkness or in an Ancient City.",
       "Tuer un être invisible ou effacé, ou passer 60 s dans le noir complet ou dans une Cité antique.",
       "What cannot be seen still leaves a trace in the network.", "Ce qu'on ne voit pas laisse quand même une trace dans le réseau."),
      (6, "transfusion", "#ffc838", "minecraft:glistering_melon_slice", "Transfusion", "Transfusion",
       "Let your Life seals heal allied bearers for 40 HP in total (not monsters, not yourself).",
       "Laisser tes sceaux de Vie soigner des porteurs alliés pour 40 PV au total (ni monstres, ni toi).",
       "You gave back what the world took from them. Now you can move what they are.", "Tu leur as rendu ce que le monde leur prenait. Tu peux maintenant déplacer ce qu'ils sont."),
      (7, "anchor", "#e850e8", "minecraft:ender_pearl", "Anchor", "Ancre",
       "Set foot in the Nether and in the End, or travel 30+ blocks with one ender pearl.",
       "Poser le pied dans le Nether et dans l'End, ou parcourir 30+ blocs avec une seule perle de l'Ender.",
       "Space folds. You remember where it creased.", "L'espace se plie. Tu te souviens de l'endroit du pli.")]
L("zy.pr.got", "Print acquired:", "Empreinte acquise :")
for n, pid, col, ic, en, fr, he, hf, ae, af in PR:
    L(f"zy.pr.{pid}", en, fr); L(f"zy.pr.{pid}.hint", he, hf)
    L(f"zy.adv.print_{pid}.t", f"Print · {en}", f"Empreinte · {fr}"); L(f"zy.adv.print_{pid}.d", ae, af)
    NOTE(170 + n, f"print_{pid}", "ok", f"PRINT ACQUIRED ▸ {en.upper()} SEAL UNLOCKED", f"EMPREINTE ACQUISE ▸ SCEAU {fr.upper()}")
    jd(os.path.join(A, "zyon", f"print_{pid}.json"),
       {"display": {"icon": {"id": ic}, "title": T(f"zy.adv.print_{pid}.t"), "description": T(f"zy.adv.print_{pid}.d"),
                    "frame": "goal", "show_toast": True, "announce_to_chat": False, "hidden": False},
        "criteria": {"granted": {"trigger": "minecraft:impossible"}}, "parent": "zy:zyon/root"})
    FN(f"prog/print/g{n}", [f"# as a ZyoN: the {en} Print (zy_prints.py)",
                            f"execute if score @s zy.pr{n} matches 1 run return 0",
                            f"scoreboard players set @s zy.pr{n} 1",
                            f"advancement grant @s only zy:zyon/print_{pid}",
                            "function zy:prog/count"] + msg(170 + n) +
       ["playsound zy:net.up player @s ~ ~ ~ 1 1.2", "playsound zy:ui.blip player @s ~ ~ ~ 0.7 1.6",
        f"particle minecraft:end_rod ~ ~1 ~ 0.5 0.8 0.5 0.05 30",
        "tellraw @s " + json.dumps(["", {"text": "◆ ", "color": col}, T("zy.pr.got", "white"), {"text": " "},
                                     T(f"zy.pr.{pid}", col, bold=True)], ensure_ascii=False)])
    FN(f"prog/print/t{n}", [f"# as a player: take the {en} Print back (admin); seals already placed stay until they end",
                            f"scoreboard players set @s zy.pr{n} 0", f"advancement revoke @s only zy:zyon/print_{pid}",
                            "function zy:prog/count"])
NOTE(170, "print_missing", "warn", "SEAL LOCKED ▸ GET ITS PRINT (CFG 8)", "SCEAU VERROUILLÉ ▸ IL FAUT SON EMPREINTE")
FN("prog/print/give", [f"execute if score #pn zy.tmp matches {n} run function zy:prog/print/g{n}" for n in range(2, 8)])
FN("prog/print/take", [f"execute if score #pn zy.tmp matches {n} run function zy:prog/print/t{n}" for n in range(2, 8)])
FN("prog/count", ["scoreboard players set @s zy.prn 0"] +
   [f"execute if score @s zy.pr{n} matches 1 run scoreboard players add @s zy.prn 1" for n in range(2, 8)])

# seal choice: by Print instead of tier (#req 0 = allowed, 99 = locked; the callers keep comparing zy.tier < #req)
W("seal/required.mcfunction", ["# #req: 0 = this seal can be chosen, 99 = locked (Siphon and Life from the start, the others need their Print)",
                               "scoreboard players set #req zy.tmp 99",
                               "execute if score @s zy.sel matches 0..1 run scoreboard players set #req zy.tmp 0"] +
  [f"execute if score @s zy.sel matches {n} if score @s zy.pr{n} matches 1 run scoreboard players set #req zy.tmp 0" for n in range(2, 8)] +
  ["execute if score @s zy.sel matches 8 if score @s zy.pr5 matches 1 run scoreboard players set #req zy.tmp 0"])
W("msg/locked_tier.mcfunction", ["# the selected seal needs its Print",
                                 "scoreboard players set @a[tag=zy.cur,limit=1] zy.note 170",
                                 "scoreboard players set @a[tag=zy.cur,limit=1] zy.msg 50",
                                 "execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.6",
                                 "execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.5"])
# Relay range: the Relay itself (x1.5) needs its Print now, its hub (x2) the Print and tier 5
subline("network/links.mcfunction", "execute if score @s zy.tier matches 1.. run scoreboard players set #rm zy.tmp 150",
        "execute if score @s zy.pr2 matches 1 run scoreboard players set #rm zy.tmp 150")
subline("network/links.mcfunction", "execute if score @s zy.tier matches 5.. run scoreboard players set #rm zy.tmp 200",
        "execute if score @s zy.tier matches 5.. if score @s zy.pr2 matches 1 run scoreboard players set #rm zy.tmp 200")
# seal upgrades: tier AND Print (a hacked seal of a type you have no Print for keeps its base effect only)
CUR = "@a[tag=zy.cur,limit=1]"
def gate_on(path, needle, who, n):
    s = rd(path); add = f" if score {who} zy.pr{n} matches 1"
    out = []
    for l in s.split("\n"):
        if needle in l and add not in l:
            i = l.index(needle) + len(needle); l = l[:i] + add + l[i:]
        out.append(l)
    wr(path, "\n".join(out))
def gate_off(path, line, who, n):
    """`line` disables something below a tier: add the same line for a missing Print"""
    s = rd(path); assert line in s, (path, line[:80])
    tier = re.search(r"if score \S+ zy\.tier matches \.\.\d+", line).group(0)
    extra = line.replace(tier, f"unless score {who} zy.pr{n} matches 1")
    if extra not in s: wr(path, s.replace(line, line + "\n" + extra, 1))
gate_on("seal/release.mcfunction", "zy.tier matches 4..", CUR, 3)
gate_on("seal/release.mcfunction", "zy.tier matches 7..", CUR, 4)
gate_on("core/half.mcfunction", "zy.tier matches 6..", "@s", 3)
gate_on("type/anchor/release.mcfunction", "zy.tier matches 7..", CUR, 7)
gate_on("type/alteration/pick.mcfunction", "zy.tier matches 5..", CUR, 4)
gate_on("type/alteration/second.mcfunction", "zy.tier matches 5..", "@s", 4)
gate_off("type/alteration/second.mcfunction", "execute if score @s zy.tier matches ..4 if score #amode zy.tmp matches 1 run return 0", "@s", 4)
gate_on("type/essence/second.mcfunction", "zy.tier matches 7..", "@s", 6)
gate_off("type/essence/drain.mcfunction", "execute if score @s zy.tier matches ..5 run scoreboard players set #bh zy.tmp 0", "@s", 6)
gate_off("type/essence/support.mcfunction", "execute if score @s zy.tier matches ..5 run scoreboard players set #ph zy.tmp 0", "@s", 6)
for l in ("execute if score @s zy.xs matches 2 if score @a[tag=zy.cur,limit=1] zy.tier matches ..5 if score #dir zy.tmp matches 1 run scoreboard players set @s zy.xs 0",
          "execute if score @s zy.xs matches ..-1 if score @a[tag=zy.cur,limit=1] zy.tier matches ..5 run scoreboard players set @s zy.xs 1"):
    gate_off("link/bopt/t6.mcfunction", l, CUR, 6)

# HUD seal names: locked by Print instead of tier
L("zy.hud.dial.lockp", "PRINT REQUIRED", "EMPREINTE REQUISE")
tp = os.path.join(P, "hud", "text.json"); tj = jl(tp)
def fix_dial(o):
    if isinstance(o, dict):
        c = o.get("condition")
        if isinstance(c, dict) and c.get("type") == "apoli:and" and len(c.get("conditions", [])) == 2:
            inner, last = c["conditions"]
            sel = [x.get("compare_to") for x in inner.get("conditions", []) if isinstance(x, dict) and x.get("objective") == "zy.sel"] if isinstance(inner, dict) else []
            if sel and last.get("objective") == "zy.tier" and sel[0] >= 2:
                n = 5 if sel[0] == 8 else sel[0]
                c["conditions"][1] = score(f"zy.pr{n}", ">=" if last["comparison"] == ">=" else "<", 1)
                if last["comparison"] == "<": o["text"] = T("zy.hud.dial.lockp", "#ff5252", font="zy:term")
        for v in o.values(): fix_dial(v)
    elif isinstance(o, list):
        for v in o: fix_dial(v)
fix_dial(tj); jd(tp, tj)

# ================================================================== Print detection (as the ZyoN, every second)
STATS = [("zy.mva", "minecraft.custom:minecraft.aviate_one_cm"), ("zy.mvh", "minecraft.custom:minecraft.horse_one_cm"),
         ("zy.mvb", "minecraft.custom:minecraft.boat_one_cm"), ("zy.mvm", "minecraft.custom:minecraft.minecart_one_cm"),
         ("zy.mvs", "minecraft.custom:minecraft.sprint_one_cm"), ("zy.pearl", "minecraft.used:minecraft.ender_pearl")]
jd(os.path.join(D, "predicate", "prog_dark.json"),
   {"condition": "minecraft:any_of", "terms": [
       {"condition": "minecraft:location_check", "predicate": {"structures": "minecraft:ancient_city"}},
       {"condition": "minecraft:location_check", "predicate": {"light": {"light": {"max": 0}}}}]})
FN("prog/detect", ["# as a ZyoN at itself, every second: watch for the Prints still missing (zy_prints.py)",
    # Relay: two of your bearers more than 10 blocks apart
    "execute if score @s zy.pr2 matches 0 as @e[tag=zy.mine,tag=!zy.cur] at @s if entity @e[tag=zy.mine,tag=!zy.cur,distance=10..] run tag @a[tag=zy.cur,limit=1] add zy.prg2",
    "execute if entity @s[tag=zy.prg2] run function zy:prog/print/g2", "tag @s remove zy.prg2",
    # Momentum: 8+ blocks per second for 15 s in a row (vanilla travel statistics, in cm)
    "scoreboard players set #mv zy.tmp 0"] +
   [f"scoreboard players operation #mv zy.tmp += @s {o_}" for o_, _ in STATS[:5]] +
   [f"scoreboard players set @s {o_} 0" for o_, _ in STATS[:5]] +
   ["execute if score #mv zy.tmp matches 800.. run scoreboard players add @s zy.mvt 1",
    "execute unless score #mv zy.tmp matches 800.. run scoreboard players set @s zy.mvt 0",
    "execute if score @s zy.pr3 matches 0 if score @s zy.mvt matches 15.. run function zy:prog/print/g3",
    # Alteration: 3 effects with particles (the hidden ones the network gives you do not count)
    "execute store result score #ef zy.tmp run data get entity @s active_effects",
    "scoreboard players set #eh zy.tmp 0",
    "execute store result score #eh zy.tmp if data entity @s active_effects[{show_particles:0b}]",
    "scoreboard players operation #ef zy.tmp -= #eh zy.tmp",
    "execute if score @s zy.pr4 matches 0 if score #ef zy.tmp matches 3.. run function zy:prog/print/g4",
    # Perception: 60 s (in total) in darkness or in an Ancient City; the kill is an advancement (zy:disc/kill_unseen)
    "execute if score @s zy.pr5 matches 0 if predicate zy:prog_dark run scoreboard players add @s zy.dkt 1",
    "execute if score @s zy.pr5 matches 0 if score @s zy.dkt matches 60.. run function zy:prog/print/g5",
    # Transfusion: zy.hlt, tenths of HP healed by Life on allied bearers (prog/heal)
    "execute if score @s zy.pr6 matches 0 if score @s zy.hlt matches 400.. run function zy:prog/print/g6",
    # Anchor: Nether + End, or one ender pearl that carries you 30+ blocks
    "execute if dimension minecraft:the_nether run scoreboard players set @s zy.dvn 1",
    "execute if dimension minecraft:the_end run scoreboard players set @s zy.dve 1",
    "execute if score @s zy.pr7 matches 0 if score @s zy.dvn matches 1 if score @s zy.dve matches 1 run function zy:prog/print/g7",
    "execute if score @s zy.pearl matches 1.. run function zy:prog/pearl_start",
    "execute if score @s zy.ept matches 1.. run function zy:prog/pearl_check"])
FN("prog/pearl_start", ["scoreboard players set @s zy.pearl 0", "scoreboard players set @s zy.ept 5",
                        "execute store result score @s zy.epx run data get entity @s Pos[0]",
                        "execute store result score @s zy.epz run data get entity @s Pos[2]"])
FN("prog/pearl_check", ["scoreboard players remove @s zy.ept 1",
                        "execute store result score #dx zy.tmp run data get entity @s Pos[0]",
                        "execute store result score #dz zy.tmp run data get entity @s Pos[2]",
                        "scoreboard players operation #dx zy.tmp -= @s zy.epx", "scoreboard players operation #dz zy.tmp -= @s zy.epz",
                        "scoreboard players operation #dx zy.tmp *= #dx zy.tmp", "scoreboard players operation #dz zy.tmp *= #dz zy.tmp",
                        "scoreboard players operation #dx zy.tmp += #dz zy.tmp",
                        "execute if score #dx zy.tmp matches 900..40000 if score @s zy.pr7 matches 0 run function zy:prog/print/g7"])

# ================================================================== discoveries (first visits) and explorer ranks
STRUCT = [("ancient_city", "minecraft:ancient_city", "Ancient City", "Cité antique"),
          ("bastion", "minecraft:bastion_remnant", "Bastion remnant", "Vestiges de bastion"),
          ("fortress", "minecraft:fortress", "Nether fortress", "Forteresse du Nether"),
          ("monument", "minecraft:monument", "Ocean monument", "Monument sous-marin"),
          ("end_city", "minecraft:end_city", "End city", "Cité de l'End"),
          ("mansion", "minecraft:mansion", "Woodland mansion", "Manoir"),
          ("trail_ruins", "minecraft:trail_ruins", "Trail ruins", "Ruines de sentier"),
          ("stronghold", "minecraft:stronghold", "Stronghold", "Fort"),
          ("trial_chambers", "minecraft:trial_chambers", "Trial chambers", "Chambres des épreuves"),
          ("desert_pyramid", "minecraft:desert_pyramid", "Desert pyramid", "Temple du désert"),
          ("jungle_pyramid", "minecraft:jungle_pyramid", "Jungle temple", "Temple de la jungle"),
          ("outpost", "minecraft:pillager_outpost", "Pillager outpost", "Avant-poste de pillards"),
          ("igloo", "minecraft:igloo", "Igloo", "Igloo"),
          ("swamp_hut", "minecraft:swamp_hut", "Witch hut", "Cabane de sorcière"),
          ("ocean_ruin", ["minecraft:ocean_ruin_cold", "minecraft:ocean_ruin_warm"], "Ocean ruins", "Ruines sous-marines"),
          ("shipwreck", ["minecraft:shipwreck", "minecraft:shipwreck_beached"], "Shipwreck", "Épave")]
BIOME = [("mushroom", "minecraft:mushroom_fields", "Mushroom fields", "Champs de champignons"),
         ("ice_spikes", "minecraft:ice_spikes", "Ice spikes", "Pics de glace"),
         ("eroded", "minecraft:eroded_badlands", "Eroded badlands", "Badlands érodées"),
         ("cherry", "minecraft:cherry_grove", "Cherry grove", "Cerisaie"),
         ("deep_dark", "minecraft:deep_dark", "Deep dark", "Abîmes"),
         ("bamboo", "minecraft:bamboo_jungle", "Bamboo jungle", "Jungle de bambous"),
         ("flower_forest", "minecraft:flower_forest", "Flower forest", "Forêt fleurie"),
         ("mangrove", "minecraft:mangrove_swamp", "Mangrove swamp", "Mangrove"),
         ("jagged", "minecraft:jagged_peaks", "Jagged peaks", "Pics escarpés"),
         ("basalt", "minecraft:basalt_deltas", "Basalt deltas", "Deltas de basalte"),
         ("warped", "minecraft:warped_forest", "Warped forest", "Forêt biscornue"),
         ("end_islands", "minecraft:small_end_islands", "Small End islands", "Petites îles de l'End")]
RS, RB = 800, 400   # Resonance for a structure / a rare biome
DA = os.path.join(A, "disc")
L("zy.disc.found", "Discovery:", "Découverte :"); L("zy.disc.res", "Resonance", "Résonance")
jd(os.path.join(DA, "root.json"), {"criteria": {"granted": {"trigger": "minecraft:impossible"}}})
def det(name, cond, reward):
    jd(os.path.join(DA, name + ".json"), {"parent": "zy:disc/root", "criteria": {"seen": cond}, "rewards": {"function": reward}})
for kind, lst, fn_ in (("s", STRUCT, "structures"), ("b", BIOME, "biomes")):
    for k, ids, en, fr in lst:
        L(f"zy.disc.{k}", en, fr)
        det(f"{kind}_{k}", {"trigger": "minecraft:location", "conditions": {"player": [
            {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"location": {fn_: ids}}}]}},
            f"zy:prog/disc/r/{kind}_{k}")
        FN(f"prog/disc/r/{kind}_{k}", ["# reward of a discovery (advancement zy:disc/...): only a ZyoN collects it, anyone else can collect it later",
                                       f"execute unless entity @s[tag=zy.z] run return run advancement revoke @s only zy:disc/{kind}_{k}",
                                       f"scoreboard players set #rw zy.tmp {RS if kind == 's' else RB}",
                                       "tellraw @s " + json.dumps(["", {"text": "◇ ", "color": "#a569f0"}, T("zy.disc.found", "gray"),
                                                                    {"text": " "}, T(f"zy.disc.{k}", "white"),
                                                                    {"text": f"  +{RS if kind == 's' else RB} ", "color": "#a569f0"},
                                                                    T("zy.disc.res", "#a569f0")], ensure_ascii=False),
                                       f"function zy:prog/disc/{'s' if kind == 's' else 'b'}"])
L("zy.disc.found", "Discovery:", "Découverte :")
NOTE(178, "disc_s", "net", f"DISCOVERY ▸ +{RS} RESONANCE", f"DÉCOUVERTE ▸ +{RS} RÉSONANCE")
NOTE(179, "disc_b", "net", f"RARE BIOME ▸ +{RB} RESONANCE", f"BIOME RARE ▸ +{RB} RÉSONANCE")
for k, n in (("s", 178), ("b", 179)):
    FN(f"prog/disc/{k}", ["scoreboard players operation @s zy.res += #rw zy.tmp", "scoreboard players add @s zy.disc 1",
                          "scoreboard players add @s zy.sync 25"] + msg(n) +
       ["playsound zy:net.confirm player @s ~ ~ ~ 0.8 1.3", "function zy:prog/explore"])
det("kill_unseen", {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": [
    {"condition": "minecraft:any_of", "terms": [
        {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"effects": {"minecraft:invisibility": {}}}},
        {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"nbt": "{Tags:[\"zy.ghosted\"]}"}}]}]}},
    "zy:prog/kill_unseen")
FN("prog/kill_unseen", ["advancement revoke @s only zy:disc/kill_unseen",
                        "execute if entity @s[tag=zy.z] if score @s zy.pr5 matches 0 run function zy:prog/print/g5"])
EXP = [(1, 3, "minecraft:compass", "Cartographer of Nothing", "Cartographe du néant",
        "3 discoveries. The Protocol pins your trail on its map.", "3 découvertes. Le Protocole épingle ta piste sur sa carte."),
       (2, 10, "minecraft:filled_map", "Wide Network", "Réseau étendu",
        "10 discoveries. Your signal has touched half a world.", "10 découvertes. Ton signal a touché la moitié d'un monde."),
       (3, 20, "minecraft:recovery_compass", "Nowhere Unknown", "Nulle part inconnu",
        "20 discoveries. There is no blank left on your file.", "20 découvertes. Il ne reste plus de blanc dans ton dossier.")]
NOTE(180, "explore", "ok", "EXPLORER RANK ▸ +1 AUGMENT POINT", "RANG D'EXPLORATEUR ▸ +1 POINT D'AUGMENT")
ex = []
for i, need, ic, en, fr, de, df in EXP:
    L(f"zy.adv.explore_{i}.t", en, fr); L(f"zy.adv.explore_{i}.d", de, df)
    jd(os.path.join(A, "zyon", f"explore_{i}.json"),
       {"display": {"icon": {"id": ic}, "title": T(f"zy.adv.explore_{i}.t"), "description": T(f"zy.adv.explore_{i}.d"),
                    "frame": "challenge" if i == 3 else "goal", "show_toast": True, "announce_to_chat": False, "hidden": False},
        "criteria": {"granted": {"trigger": "minecraft:impossible"}}, "parent": "zy:zyon/root"})
    ex += [f"execute if score @s zy.disc matches {need}.. unless entity @s[advancements={{zy:zyon/explore_{i}=true}}] run function zy:prog/explore_note",
           f"execute if score @s zy.disc matches {need}.. run advancement grant @s only zy:zyon/explore_{i}"]
FN("prog/explore", ex)
FN("prog/explore_note", msg(180))

# ================================================================== support Resonance, Siphon wear, keystones
FN("prog/heal", ["# as the wounded bearer a Life seal just healed (#tot tenths of HP): an ally, not a monster, not the ZyoN",
                 f"scoreboard players operation {CUR} zy.hlt += #tot zy.tmp",
                 "scoreboard players operation #rw zy.tmp = #tot zy.tmp", "scoreboard players operation #rw zy.tmp += #tot zy.tmp",
                 f"scoreboard players operation {CUR} zy.res += #rw zy.tmp",
                 f"execute if score {CUR} zy.a15 matches 1 run function zy:prog/key/vital"])
FN("prog/key/vital", ["# Support keystone: you are healed by a third of what Life gave the ally (power zy:prog/keyheal)",
                      "scoreboard players operation #kv zy.tmp = #tot zy.tmp", "scoreboard players set #c3 zy.tmp 3",
                      "scoreboard players operation #kv zy.tmp /= #c3 zy.tmp",
                      f"scoreboard players operation {CUR} zy.khl += #kv zy.tmp",
                      f"execute if score {CUR} zy.khl matches 128.. run scoreboard players set {CUR} zy.khl 127"])
heal = []
for b in (64, 32, 16, 8, 4, 2, 1):
    heal.append({"type": "apoli:if_else", "condition": score("zy.khl", ">=", b),
                 "if_action": seq({"type": "apoli:heal", "amount": b / 10}, cmd(f"scoreboard players remove @s zy.khl {b}"))})
jd(os.path.join(P, "prog", "keyheal.json"), {"type": "apoli:action_over_time", "hidden": True, "interval": 1,
                                              "condition": score("zy.khl", ">=", 1), "entity_action": seq(*heal)})
after("type/life/spread.mcfunction", "execute if score #tot zy.tmp matches 1.. run function zy:type/life/heal_mark",
      ["execute if score #tot zy.tmp matches 1.. if entity @s[type=!#zy:hostile,tag=!zy.cur] run function zy:prog/heal"], "zy:prog/heal")
FN("prog/support", ["# as a ZyoN giving its own stats (Transfusion on yourself): +3 Resonance per bearer helped (4 max) and second",
                    "scoreboard players set #sup zy.tmp 0",
                    "execute if score #pa zy.tmp matches 1.. run scoreboard players set #sup zy.tmp 1",
                    "execute if score #pt zy.tmp matches 1.. run scoreboard players set #sup zy.tmp 1",
                    "execute if score #ph zy.tmp matches 1.. run scoreboard players set #sup zy.tmp 1",
                    "execute if score #sup zy.tmp matches 0 run return 0",
                    "execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur]",
                    "execute if score #n zy.tmp matches 5.. run scoreboard players set #n zy.tmp 4",
                    "scoreboard players set #c3 zy.tmp 3", "scoreboard players operation #n zy.tmp *= #c3 zy.tmp",
                    "scoreboard players operation @s zy.res += #n zy.tmp"])
append("type/essence/support.mcfunction", ["function zy:prog/support"], "zy:prog/support")
# Siphon wear: its Resonance only (the Flux it feeds you does not change)
subline("type/siphon/second.mcfunction", "scoreboard players operation @a[tag=zy.cur,limit=1] zy.res += #g zy.tmp",
        "function zy:prog/siph_res")
FN("prog/siph_res", ["# as a Siphon source: Resonance = #g x (100 - wear %) / 100",
                     "scoreboard players operation #rg zy.tmp = #g zy.tmp", "scoreboard players set #sw zy.tmp 100",
                     f"scoreboard players operation #sw zy.tmp -= {CUR} zy.sdim",
                     "scoreboard players operation #rg zy.tmp *= #sw zy.tmp", "scoreboard players operation #rg zy.tmp /= #100 zy.tmp",
                     f"scoreboard players operation {CUR} zy.res += #rg zy.tmp", f"scoreboard players operation {CUR} zy.sgs += #rg zy.tmp",
                     f"scoreboard players set {CUR} zy.sact 1"])
NOTE(181, "siph_worn", "warn", "SIPHON WORN ▸ ITS RESONANCE -10 %", "SIPHON USÉ ▸ SA RÉSONANCE -10 %")
NOTE(182, "siph_fresh", "ok", "SIPHON RESTED ▸ FULL RESONANCE AGAIN", "SIPHON REPOSÉ ▸ RÉSONANCE PLEINE")
FN("prog/wear_up", ["scoreboard players set @s zy.sst 0", "execute if score @s zy.sdim matches 60.. run return 0",
                    "scoreboard players add @s zy.sdim 10"] + msg(181, 40))
FN("prog/wear_down", ["# Resonance from anything but the Siphon: -1 % of wear per 25", "scoreboard players set #c25 zy.tmp 25",
                      "scoreboard players operation #og zy.tmp /= #c25 zy.tmp", "scoreboard players operation @s zy.sdim -= #og zy.tmp",
                      "execute if score @s zy.sdim matches ..0 run function zy:prog/wear_clear"])
FN("prog/wear_rest", ["scoreboard players set @s zy.sid 0", "scoreboard players remove @s zy.sdim 10",
                      "execute if score @s zy.sdim matches ..0 run function zy:prog/wear_clear"])
FN("prog/wear_clear", ["scoreboard players set @s zy.sdim 0"] + msg(182, 40))
# Control keystone: a leashed Momentum bearer holds the ground around it
append("type/momentum/drift.mcfunction",
       [f"execute if score @s zy.mm matches 2 if score {CUR} zy.a16 matches 1 run effect give @e[type=#zy:hostile,tag=!zy.m,distance=..4] minecraft:slowness 1 1 true",
        f"execute if score @s zy.mm matches 2 if score {CUR} zy.a16 matches 1 run effect give @e[type=#zy:hostile,tag=!zy.m,distance=..4] minecraft:weakness 1 0 true",
        f"execute if score @s zy.mm matches 2 if score {CUR} zy.a16 matches 1 if entity @e[type=#zy:hostile,tag=!zy.m,distance=..4] run particle minecraft:dust{{color:[0.25,0.61,1.0],scale:1.2}} ~ ~0.2 ~ 2 0.1 2 0 12 force"],
       "zy.a16")
# Siphon keystone: surplus Flux charges the Pulse
append("type/siphon/overflow.mcfunction", ["execute if score @s zy.a17 matches 1 run function zy:prog/key/overcharge"], "zy:prog/key/overcharge")
FN("prog/key/overcharge", ["# 3 Flux of surplus: the Pulse recharges 10 s faster; if it is already ready, it stores a second charge",
                           "execute unless score @s zy.pulsecd matches 1.. run scoreboard players set @s zy.pch 1",
                           "scoreboard players remove @s[scores={zy.pulsecd=1..}] zy.pulsecd 200",
                           "execute if score @s zy.pulsecd matches ..-1 run scoreboard players set @s zy.pulsecd 0",
                           "particle minecraft:electric_spark ~ ~1 ~ 0.4 0.6 0.4 0.1 12 force"])
before("core/pulse_logic.mcfunction", "execute if score @s zy.pulsecd matches 1.. run return run function zy:msg/pulse_cd",
       ["execute if score @s zy.pulsecd matches 1.. if score @s zy.pch matches 1.. run function zy:prog/key/burst"], "zy:prog/key/burst")
FN("prog/key/burst", ["# the stored charge fires the Pulse during its cooldown", "scoreboard players set @s zy.pch 0",
                      "scoreboard players set @s zy.pulsecd 0"])

# ================================================================== per second, migration, tree refund
NOTE(183, "tree_rebuilt", "info", "AUGMENT TREE REBUILT ▸ POINTS REFUNDED", "ARBRE REFAIT ▸ POINTS REMBOURSÉS")
OBJ0 = ["zy.pr2", "zy.pr3", "zy.pr4", "zy.pr5", "zy.pr6", "zy.pr7", "zy.prn", "zy.hlt", "zy.dkt", "zy.dvn", "zy.dve", "zy.mvt",
        "zy.ept", "zy.epx", "zy.epz", "zy.disc", "zy.sdim", "zy.sst", "zy.sid", "zy.sgs", "zy.sact", "zy.rlast", "zy.khl", "zy.pch"]
OLD = {2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6}   # tier that used to unlock each seal
mig = ["# as a ZyoN, once: Prints from the tier you already had (no toast spam for the others)"] + \
      [f"scoreboard players add @s {o_} 0" for o_ in OBJ0] + \
      [f"execute if score @s zy.tier matches {t}.. run scoreboard players set @s zy.pr{n} 1" for n, t in OLD.items()] + \
      [f"execute if score @s zy.pr{n} matches 1 run advancement grant @s only zy:zyon/print_{pid}" for n, pid, *_ in PR] + \
      [f"execute if score @s zy.pr{n} matches 0 run advancement revoke @s only zy:zyon/print_{pid}" for n, pid, *_ in PR] + \
      ["scoreboard players operation @s zy.rlast = @s zy.res", "function zy:prog/count", "scoreboard players set @s zy.prv 1"]
FN("prog/migrate", mig)
FN("prog/tree1", ["# the augment tree changed shape: refund it once (stage 1: wipe the tree, stage 2 in prog/second: give the points back)",
                  "execute if score @s zy.spgiven matches 1.. run tag @s add zy.trn",
                  "scoreboard players set @s zy.spreset 1", "scoreboard players set @s zy.sppend 0", "scoreboard players set @s zy.trv 1"])
FN("prog/tree2", ["scoreboard players set @s zy.spgiven 0", "scoreboard players set @s zy.sppend 0", "scoreboard players set @s zy.trv 2",
                  "execute if entity @s[tag=zy.trn] run scoreboard players set @s zy.note 183",
                  "execute if entity @s[tag=zy.trn] run scoreboard players set @s zy.msg 60", "tag @s remove zy.trn"])
FN("prog/second", ["# as a ZyoN, every second (core/second; zy_prints.py)",
                   "execute unless score @s zy.prv matches 1.. run function zy:prog/migrate",
                   "execute unless score @s zy.trv matches 1.. run function zy:prog/tree1",
                   "execute if score @s zy.trv matches 1 if score @s zy.spreset matches 0 run function zy:prog/tree2",
                   "function zy:prog/detect",
                   # Siphon wear
                   "execute if score @s zy.sact matches 1 run scoreboard players add @s zy.sst 1",
                   "execute if score @s zy.sact matches 1 run scoreboard players set @s zy.sid 0",
                   "execute unless score @s zy.sact matches 1 run scoreboard players set @s zy.sst 0",
                   "execute unless score @s zy.sact matches 1 if score @s zy.sdim matches 1.. run scoreboard players add @s zy.sid 1",
                   "execute if score @s zy.sst matches 60.. run function zy:prog/wear_up",
                   "execute if score @s zy.sid matches 60.. run function zy:prog/wear_rest",
                   "scoreboard players operation #og zy.tmp = @s zy.res",
                   "scoreboard players operation #og zy.tmp -= @s zy.rlast",
                   "scoreboard players operation #og zy.tmp -= @s zy.sgs",
                   "execute if score #og zy.tmp matches 25.. if score @s zy.sdim matches 1.. run function zy:prog/wear_down",
                   "scoreboard players operation @s zy.rlast = @s zy.res",
                   "scoreboard players set @s zy.sgs 0", "scoreboard players set @s zy.sact 0"])
append("core/second.mcfunction", ["function zy:prog/second"], "zy:prog/second")
# augment points: +1 per Print, +1 per explorer rank
for f_ in ("aug/points.mcfunction",):
    after(f_, "execute if entity @s[advancements={zy:zyon/oath=true}] run scoreboard players add #exp zy.tmp 1",
          ["execute if score @s zy.prn matches 1.. run scoreboard players operation #exp zy.tmp += @s zy.prn"] +
          [f"execute if entity @s[advancements={{zy:zyon/explore_{i}=true}}] run scoreboard players add #exp zy.tmp 1" for i in (1, 2, 3)],
          "zy.prn")
# losing the origin starts it all over (Resonance is reset there too)
WIPE = [f"scoreboard players reset @s {o_}" for o_ in OBJ0 + ["zy.prv", "zy.trv", "zy.a15", "zy.a16", "zy.a17"]] + \
       ["advancement revoke @s from zy:disc/root"] + [f"advancement revoke @s only zy:zyon/print_{pid}" for _, pid, *_ in PR] + \
       [f"advancement revoke @s only zy:zyon/explore_{i}" for i in (1, 2, 3)]
for f_ in ("origin/wipe_all.mcfunction", "origin/wipe_op.mcfunction"):
    append(f_, ["# Prints, discoveries, Siphon wear (zy_prints.py)"] + WIPE, "zy_prints.py")

# objectives
LO = ["# Prints and progression (zy_prints.py)"] + [f"scoreboard objectives add {o_} dummy" for o_ in OBJ0 + ["zy.prv", "zy.trv", "zy.a15", "zy.a16", "zy.a17"]] + \
     [f"scoreboard objectives add {o_} {c}" for o_, c in STATS]
s = rd("load.mcfunction"); s = "\n".join(l for l in s.rstrip("\n").split("\n") if l not in LO) + "\n" + "\n".join(LO) + "\n"
wr("load.mcfunction", s)

# ================================================================== augment tree in three branches
TREE = {  # node: (parent, cost, placement, excludes)
    # Support
    "flux_buffer": ("zy:zyon", 1, [1, 0], []), "vital": ("zy:flux_buffer", 2, [0, 1], []),
    "thermal": ("zy:flux_buffer", 2, [2, 1], []), "redundancy": ("zy:vital", 2, [0, 2], []),
    "breaker": ("zy:thermal", 3, [2, 2], []), "key_support": ("zy:redundancy", 4, [1, 3], ["zy:key_control", "zy:key_siphon"]),
    # Control
    "antenna": ("zy:zyon", 2, [4.5, 0], []), "bandwidth": ("zy:antenna", 3, [3.5, 1], ["zy:amplifier"]),
    "amplifier": ("zy:antenna", 2, [5.5, 1], ["zy:bandwidth"]), "remote": ("zy:antenna", 3, [4.5, 1], []),
    "persist": ("zy:remote", 2, [4.5, 2], []), "firewall": ("zy:remote", 3, [3.5, 2], []),
    "key_control": ("zy:persist", 4, [4.5, 3], ["zy:key_support", "zy:key_siphon"]),
    # Siphon
    "hiflow": ("zy:zyon", 3, [8, 0], []), "quickpulse": ("zy:hiflow", 3, [7, 1], ["zy:stableoath"]),
    "stableoath": ("zy:hiflow", 4, [9, 1], ["zy:quickpulse"]), "jammer": ("zy:hiflow", 2, [8, 1], []),
    "key_siphon": ("zy:jammer", 4, [8, 2], ["zy:key_support", "zy:key_control"])}
KEYS = {"key_support": (15, "Vital Echo", "Écho vital",
                        "SUPPORT KEYSTONE · When Life heals an allied bearer, you are healed by a third of it.",
                        "CLEF SOUTIEN · Quand la Vie soigne un porteur allié, tu es soigné d'un tiers de ce soin."),
        "key_control": (16, "Containment Field", "Champ de contention",
                        "CONTROL KEYSTONE · A Momentum bearer on a leash holds the ground: unsealed hostiles within 4 blocks are slowed and weakened.",
                        "CLEF CONTRÔLE · Un porteur d'Élan en laisse tient le terrain : les hostiles non scellés à 4 blocs sont ralentis et affaiblis."),
        "key_siphon": (17, "Overcharge", "Surcharge",
                       "SIPHON KEYSTONE · Surplus Flux charges the Pulse: 10 s faster per 3 Flux, and a second charge when it is ready.",
                       "CLEF SIPHON · Le surplus de Flux charge l'Impulsion : 10 s de moins par 3 Flux, et une 2e charge quand elle est prête.")}
for k, (a, en, fr, de, df) in KEYS.items():
    L(f"zy.aug.{k}.n", en, fr); L(f"zy.aug.{k}.d", de, df)
    jd(os.path.join(P, "aug", "flag", f"{k}.json"),
       {"type": "apoli:action_on_callback", "hidden": True,
        **{f"entity_action_{e}": cmd(f"scoreboard players set @s zy.a{a} {1 if e in ('added', 'gained') else 0}") for e in ("added", "gained", "removed", "lost")}})
    jd(os.path.join(ST, f"{k}.json"),
       {"parent": TREE[k][0], "name": T(f"zy.aug.{k}.n"), "description": T(f"zy.aug.{k}.d"),
        "icon": {"texture": "zy:textures/gui/badge/warn.png", "width": 16, "height": 16}, "frame": "challenge",
        "cost": {"points": TREE[k][1]}, "placement": TREE[k][2], "excludes": TREE[k][3], "powers": [f"zy:aug/flag/{k}"]})
for k, (par, cost, pl, exc) in TREE.items():
    if k in KEYS: continue
    p_ = os.path.join(ST, k + ".json"); o = jl(p_)
    o["parent"], o["cost"], o["placement"] = par, {"points": cost}, pl
    if exc: o["excludes"] = exc
    else: o.pop("excludes", None)
    jd(p_, o)
L("zy.aug.vital.d", "+15% Life transfer.", "+15 % de transfert de Vie.")
L("zy.aug.hiflow.d", "3 Siphons instead of 2, +25% Flux siphoned.", "3 Siphons au lieu de 2, +25 % de Flux siphonné.")
L("zy.tree.desc", "Three branches: Support (left), Control (centre), Siphon (right); one keystone at the end of each, only one keystone in all. Points: 2 per tier, 1 per feat, 1 per Print, 1 per explorer rank.",
  "Trois branches : Soutien (gauche), Contrôle (centre), Siphon (droite) ; une clef au bout de chacune, une seule clef en tout. Points : 2 par palier, 1 par exploit, 1 par Empreinte, 1 par rang d'explorateur.")

# ================================================================== console: Prints tab (page 5), trigger 8, help, admin
L("zy.menu.tab.prints", "Prints", "Empreintes")
L("zy.pr.menu.title", "━━ SEAL PRINTS ━━", "━━ EMPREINTES DE SCEAUX ━━")
L("zy.pr.menu.base", "Siphon and Life: from the start. The others, in any order:", "Siphon et Vie : dès le départ. Les autres, dans l'ordre que tu veux :")
L("zy.pr.menu.ok", "✔ acquired", "✔ acquise")
L("zy.pr.menu.more", "Tiers still give the power (seals, range, upgrades). /trigger zy.cfg set 8: discoveries and Siphon wear in the chat.",
  "Les paliers donnent toujours la puissance (sceaux, portée, améliorations). /trigger zy.cfg set 8 : découvertes et usure du Siphon dans le chat.")
mp_ = os.path.join(P, "menu.json"); m = jl(mp_)
els = [e for e in m["elements"] if "zy.pr." not in json.dumps(e) and "zy.menu.tab.prints" not in json.dumps(e)]
TABX = {"zy.menu.tab.keys": 6, "zy.menu.tab.hud": 56, "zy.menu.tab.net": 106, "zy.menu.tab.team": 156}
for e in els:
    t = e.get("text"); k = t.get("translate") if isinstance(t, dict) else None
    if k in TABX: e["x"], e["width"] = TABX[k], 48
    if k == "zy.menu.close": e["x"], e["width"] = 258, 56
def pg5(*c): return AND(score("zy.mpage", "==", 5), *c)
new = [{"type": "apoli:button", "text": T("zy.menu.tab.prints"), "x": 206, "y": 6, "width": 50, "height": 18,
        "text_color": "#A0E8FF", "hover_text_color": "#FFFFFF", "press_condition": score("zy.mpage", "!=", 5),
        "action_on_press": seq(cmd("scoreboard players set @s zy.mpage 5"), cmd("playsound zy:ui.blip player @s ~ ~ ~ 0.5 1.4"))},
       {"type": "apoli:text", "text": T("zy.pr.menu.title", "aqua", bold=True), "x": 10, "y": 30, "width": 300, "condition": pg5()},
       {"type": "apoli:text", "text": T("zy.pr.menu.base", "gray"), "x": 10, "y": 44, "width": 300, "scale": 0.8, "condition": pg5()}]
for i, (n, pid, col, *_r) in enumerate(PR):
    y = 58 + i * 21
    new.append({"type": "apoli:text", "text": T(f"zy.pr.{pid}", col, bold=True), "x": 10, "y": y, "width": 80, "condition": pg5()})
    new.append({"type": "apoli:text", "text": T("zy.pr.menu.ok", "#60dc60"), "x": 92, "y": y, "width": 218,
                "condition": pg5(score(f"zy.pr{n}", ">=", 1))})
    new.append({"type": "apoli:text", "text": T(f"zy.pr.{pid}.hint", "#a8a8c0"), "x": 92, "y": y, "width": 218, "scale": 0.75,
                "condition": pg5(score(f"zy.pr{n}", ">=", 1, inv=True))})
new.append({"type": "apoli:text", "text": T("zy.pr.menu.more", "dark_aqua"), "x": 10, "y": 188, "width": 300, "scale": 0.75, "condition": pg5()})
m["elements"] = els + new
jd(mp_, m)
L("zy.pr.st.title", "━━ PROGRESSION ━━", "━━ PROGRESSION ━━")
L("zy.pr.st.prints", "Prints", "Empreintes"); L("zy.pr.st.disc", "Discoveries", "Découvertes")
L("zy.pr.st.wear", "Siphon wear (its Resonance)", "Usure du Siphon (sa Résonance)")
L("zy.pr.st.heal", "Life healing given to allies (HP ×10)", "Soins de Vie donnés aux alliés (PV ×10)")
def sc(o_): return {"score": {"name": "@s", "objective": o_}, "color": "white"}
FN("prog/status", ["# trigger zy.cfg 8 (with the Prints tab)",
                   "tellraw @s " + json.dumps(["", T("zy.pr.st.title", "aqua", bold=True), "\n",
                                               T("zy.pr.st.prints", "gray"), " ", sc("zy.prn"), {"text": " / 6   ", "color": "white"},
                                               T("zy.pr.st.disc", "gray"), " ", sc("zy.disc"), {"text": f" / {len(STRUCT) + len(BIOME)}", "color": "white"}, "\n",
                                               T("zy.pr.st.wear", "gray"), " -", sc("zy.sdim"), {"text": " %", "color": "white"}, "   ",
                                               T("zy.pr.st.heal", "gray"), " ", sc("zy.hlt")], ensure_ascii=False)])
CFG = ["execute if score @s zy.cfg matches 8 run scoreboard players set @s zy.mpage 5",
       "execute if score @s zy.cfg matches 8 run function zy:prog/status",
       "execute if score @s zy.cfg matches 8 run function zy:menu/open"]
s = rd("cfg/run.mcfunction")
s = "\n".join(l for l in s.rstrip("\n").split("\n") if l not in CFG) + "\n"
s = s.replace("scoreboard players set @s zy.cfg 0\n", "\n".join(CFG) + "\nscoreboard players set @s zy.cfg 0\n", 1)
wr("cfg/run.mcfunction", s)
L("zy.cfg.k14", "▸ Seal Prints, discoveries: /trigger zy.cfg set 8", "▸ Empreintes de sceaux, découvertes : /trigger zy.cfg set 8")
h = rd("cfg/help.mcfunction")
if "zy.cfg.k14" not in h:
    h = h.rstrip("\n"); assert h.endswith("]")
    wr("cfg/help.mcfunction", h[:-1] + ', "\\n", ' + TJ("zy.cfg.k14", "gray") + "]\n")
# admin: give / take Prints
FN("admin/print_give", ["# op: /function zy:admin/print_give {name:\"Steve\",n:3}  (n = 2 Relay .. 7 Anchor)",
                        "$scoreboard players set #pn zy.tmp $(n)", "$execute as $(name) at @s run function zy:prog/print/give"])
FN("admin/print_take", ["# op: /function zy:admin/print_take {name:\"Steve\",n:3}",
                        "$scoreboard players set #pn zy.tmp $(n)", "$execute as $(name) run function zy:prog/print/take"])
FN("admin/print_all", ["# op: /function zy:admin/print_all {name:\"Steve\"}"] +
   [f"$execute as $(name) at @s run function zy:prog/print/g{n}" for n in range(2, 8)])
L("zy.pr.admin.give", "give a Print (n: 2 Relay, 3 Momentum, 4 Alteration, 5 Perception, 6 Transfusion, 7 Anchor)",
  "donner une Empreinte (n : 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre)")
L("zy.pr.admin.take", "take a Print back", "retirer une Empreinte")
L("zy.pr.admin.all", "give all six Prints", "donner les six Empreintes")
ah = rd("admin/help.mcfunction")
if "zy:admin/print_give" not in ah:
    rows = []
    for c, k in (("zy:admin/print_give {name:\"Player\",n:3}", "zy.pr.admin.give"), ("zy:admin/print_take {name:\"Player\",n:3}", "zy.pr.admin.take"),
                 ("zy:admin/print_all {name:\"Player\"}", "zy.pr.admin.all")):
        rows.append("tellraw @s " + json.dumps(["", {"text": "/function " + c.split(" {")[0], "color": "aqua",
                                                     "clickEvent": {"action": "suggest_command", "value": "/function " + c}},
                                                {"text": "  " + c.split(" ", 1)[1], "color": "dark_aqua"}, {"text": "  "}, T(k, "gray")], ensure_ascii=False))
    wr("admin/help.mcfunction", ah.rstrip("\n") + "\n" + "\n".join(rows) + "\n")

# ================================================================== origin power list, texts of the origin
op = os.path.join(D, "origins", "zyon.json"); o = jl(op)
if "zy:prog/keyheal" not in o["powers"]: o["powers"].append("zy:prog/keyheal")
jd(op, o)
L("zy.power.seals.desc", "§7Eight link protocols: §5Siphon§7 and §cLife§7 from the start, the others §bunlocked by their Print§7, in any order.",
  "§7Huit protocoles de liaison : §5Siphon§7 et §cVie§7 dès le départ, les autres §bdéverrouillés par leur Empreinte§7, dans l'ordre que tu veux.")
L("zy.badge.seals.t01", "§b§lFROM THE START\n§f§5Siphon §8→ §7feeds + regenerates you\n§f§cLife §8→ §7wounds split 30→65 %, the wounded is healed\n§b§lPRINTS §7(any order)\n§f§6Relay §8→ §72 bearers 10+ blocks apart",
  "§b§lDÈS LE DÉPART\n§f§5Siphon §8→ §7te nourrit + régénère\n§f§cVie §8→ §7blessures réparties 30→65 %, le blessé est soigné\n§b§lEMPREINTES §7(dans n'importe quel ordre)\n§f§6Relais §8→ §72 porteurs à 10+ blocs l'un de l'autre")
L("zy.badge.seals.t24", "§b§lPRINTS\n§f§9Momentum §8→ §7travel fast 15 s (elytra, horse, boat)\n§f§aAlteration §8→ §73 effects at once\n§f§fPerception §8→ §7kill an unseen being, or 60 s in the dark / an Ancient City",
  "§b§lEMPREINTES\n§f§9Élan §8→ §7voyager vite 15 s (élytres, cheval, bateau)\n§f§aAltération §8→ §73 effets à la fois\n§f§fPerception §8→ §7tuer un être invisible, ou 60 s dans le noir / une Cité antique")
L("zy.badge.seals.t56", "§b§lPRINTS\n§f§eTransfusion §8→ §7Life heals allies for 40 HP\n§f§dAnchor §8→ §7Nether + End, or one pearl 30+ blocks\n§7Tiers still give the power: seal slots, range, upgrades.\n§7Console: /trigger zy.cfg set 8",
  "§b§lEMPREINTES\n§f§eTransfusion §8→ §7la Vie soigne tes alliés de 40 PV\n§f§dAncre §8→ §7Nether + End, ou une perle à 30+ blocs\n§7Les paliers donnent toujours la puissance : sceaux, portée, améliorations.\n§7Console : /trigger zy.cfg set 8")
# seal badges: "Relay, tier 1" -> "Relay"; Erase no longer has a ghost team
cur = {fn: jl(os.path.join(LANG, fn)) for fn in ("en_us.json", "fr_fr.json")}
for k in ("relay", "momentum", "alteration", "erase", "essence", "anchor"):
    e_, f_ = cur["en_us.json"].get(f"zy.badge.seal.{k}", ""), cur["fr_fr.json"].get(f"zy.badge.seal.{k}", "")
    e_ = re.sub(r", tier \d §8│", " §8│", e_); f_ = re.sub(r", palier \d §8│", " §8│", f_)
    e_ = e_.replace("invisible, ghost team, cannot rush", "invisible to the not erased (the erased see each other), cannot rush")
    f_ = f_.replace("invisible, équipe fantôme, ne peut plus foncer", "invisible pour les non-effacés (les effacés se voient entre eux), ne peut plus foncer")
    if e_: L(f"zy.badge.seal.{k}", e_, f_)
L("zy.badge.seal.siphon", "§5▸ Siphon §8│ §7feeds you and regenerates you. The source is weakened and slowed, and tires: its yield drops to a quarter, then comes back when you let it rest. Full Flux: the surplus turns into Absorption (tier 5+) and Resonance. Farmed alone for long, its Resonance wears out (-10 %/min, 60 % max): discoveries, events, contracts and support give it back.",
  "§5▸ Siphon §8│ §7te nourrit et te régénère. La source est affaiblie et ralentie, et se fatigue : son rendement tombe au quart, puis revient si tu la laisses souffler. Flux plein : le surplus devient Absorption (palier 5+) et Résonance. Farmé seul longtemps, sa Résonance s'use (-10 %/min, 60 % max) : découvertes, événements, contrats et soutien la rétablissent.")

# ================================================================== write functions, plate notes, lang
for path, ls in F_.items(): W(path + ".mcfunction", ls)
tj = jl(tp)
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
wmax = 0
for n, (k, kind) in sorted(NOTES.items()):
    w = max(tw(EN[k]), tw(FR[k])) + 13; wmax = max(wmax, w)
    lk.append(f"execute if score @s zy.note matches {n} run return run scoreboard players set #pw zy.tmp {ICON[kind][2] * 1000 + min(w, 999)}")
W("hud/plate_lookup.mcfunction", lk)
for fn, src in (("en_us.json", EN), ("fr_fr.json", FR)):
    p_ = os.path.join(LANG, fn); d_ = jl(p_); d_.update(src); jd(p_, d_)
print("prints applied:", len(F_), "functions,", len(NOTES), "notes (widest", wmax, "),", len(EN), "texts,",
      len(STRUCT) + len(BIOME), "discoveries")
