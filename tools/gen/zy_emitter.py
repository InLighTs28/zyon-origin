# ZyoN — Sigilite + Link Emitter (4 tiers) + close-range doctrine. Re-runnable generator.
import json, os, math
from PIL import Image

INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy")
DM = os.path.join(INST, "datapacks", "ZyoN", "data", "minecraft")
RA = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets")
R = os.path.join(RA, "zy")

def wj(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(obj, open(path, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
def wf(path, lines):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
def jtxt(key, fb, **kw):
    d = {"translate": key, "fallback": fb}; d.update(kw); return d
def snbt_json(o): return "'" + json.dumps(o, ensure_ascii=False).replace("'", "\\'") + "'"

# ======================================================================= texts
EN, FR = {}, {}
def L(key, en, fr): EN[key] = en; FR[key] = fr; return key

TIERS = [  # tier, CMD, metal, max packets, recharge ticks, range blocks, cost (0.1 hunger), colour
    (1, 7311, "Iron",      2, 200, 6, 20, (0.78, 0.80, 0.84)),
    (2, 7312, "Gold",      3, 160, 8, 20, (1.00, 0.80, 0.30)),
    (3, 7313, "Diamond",   3, 140, 10, 15, (0.40, 0.95, 0.95)),
    (4, 7314, "Netherite", 4, 100, 12, 10, (0.36, 0.30, 0.34)),
]
METAL_FR = {"Iron": "fer", "Gold": "or", "Diamond": "diamant", "Netherite": "netherite"}
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}

L("zy.item.sigilite", "Sigilite Shard", "Éclat de Sigilite")
L("zy.item.sigilite.l1", "A splinter of crystallised network memory.", "Un éclat de mémoire de réseau cristallisée.")
L("zy.item.sigilite.l2", "Only a ZyoN feels it inside deepslate ores.", "Seul un ZyoN le sent dans les minerais de deepslate.")
for t, cmd, metal, mx, rec, rng, cost, col in TIERS:
    L(f"zy.item.emitter.{t}", f"Link Emitter Mk {ROMAN[t]}", f"Émetteur de liaison Mk {ROMAN[t]}")
    L(f"zy.item.emitter.{t}.l1", f"{metal} frame · {mx} packets · {rng} blocks · recharge {rec // 20} s",
      f"Châssis {METAL_FR[metal]} · {mx} paquets · {rng} blocs · recharge {rec // 20} s")
L("zy.item.emitter.l2", "Off-hand · ZyoN only · deals no damage", "Main secondaire · ZyoN seulement · aucun dégât")
L("zy.item.emitter.l3", "Charge your hand, then right-click the air: the armed seal flies.",
  "Charge ta main, puis clic droit dans le vide : le sceau armé part.")

def lore_lines(*keys):
    return [{"translate": k, "fallback": EN[k], "color": c, "italic": False} for k, c in keys]

SHARD_COMP = {
    "minecraft:custom_model_data": 7300,
    "minecraft:max_stack_size": 64,
    "minecraft:enchantment_glint_override": False,
    "minecraft:rarity": "uncommon",
    "minecraft:item_name": {"translate": "zy.item.sigilite", "fallback": EN["zy.item.sigilite"]},
    "minecraft:lore": lore_lines(("zy.item.sigilite.l1", "gray"), ("zy.item.sigilite.l2", "dark_purple")),
    "minecraft:custom_data": "{zy:{shard:1}}",
}
def comp_to_snbt(c):
    parts = []
    for k, v in c.items():
        if k in ("minecraft:item_name",): parts.append(f'"{k}":{snbt_json(v)}')
        elif k == "minecraft:lore": parts.append(f'"{k}":[' + ",".join(snbt_json(x) for x in v) + "]")
        elif k == "minecraft:custom_data": parts.append(f'"{k}":{{zy:{{shard:1}}}}')
        elif isinstance(v, bool): parts.append(f'"{k}":{"true" if v else "false"}')
        elif isinstance(v, str): parts.append(f'"{k}":"{v}"')
        else: parts.append(f'"{k}":{v}')
    return "{" + ",".join(parts) + "}"
SHARD_SNBT = '{id:"minecraft:debug_stick",count:1,components:' + comp_to_snbt(SHARD_COMP) + "}"

# ======================================================================= DP: tags, predicates
wj(f"{D}/tags/block/sigilite_sources.json", {"values": [
    {"id": "#c:ores_in_ground/deepslate", "required": False},
    "minecraft:deepslate_coal_ore", "minecraft:deepslate_iron_ore", "minecraft:deepslate_copper_ore",
    "minecraft:deepslate_gold_ore", "minecraft:deepslate_redstone_ore", "minecraft:deepslate_lapis_ore",
    "minecraft:deepslate_diamond_ore", "minecraft:deepslate_emerald_ore", "minecraft:amethyst_cluster"]})
wj(f"{D}/tags/block/packet_pass.json", {"values": ["#minecraft:replaceable", "#minecraft:flowers", "#minecraft:saplings",
    "minecraft:light", "#minecraft:wool_carpets", "minecraft:torch", "minecraft:wall_torch", "minecraft:soul_torch", "minecraft:soul_wall_torch"]})
wj(f"{D}/tags/damage_type/ranged_or_spell.json", {"values": [
    "#minecraft:is_projectile", {"id": "#c:is_magic", "required": False},
    "minecraft:magic", "minecraft:indirect_magic", "minecraft:sonic_boom", "minecraft:dragon_breath"]})
for n, p in (("chance_8", 0.08), ("chance_50", 0.5)):
    wj(f"{D}/predicate/{n}.json", {"condition": "minecraft:random_chance", "chance": p})

# ======================================================================= DP: Sigilite drops
wf(f"{D}/function/sigilite/ore.mcfunction", [
    "# deepslate ores & amethyst clusters broken by a ZyoN (block position context)",
    "execute if predicate zy:chance_8 run function zy:sigilite/drop"])
wf(f"{D}/function/sigilite/debris.mcfunction", [
    "function zy:sigilite/drop",
    "execute if predicate zy:chance_50 run function zy:sigilite/drop"])
wf(f"{D}/function/sigilite/drop.mcfunction", [
    f"execute align xyz positioned ~0.5 ~0.5 ~0.5 run summon minecraft:item ~ ~ ~ {{Item:{SHARD_SNBT},PickupDelay:10s,Motion:[0.0d,0.2d,0.0d]}}",
    "execute align xyz positioned ~0.5 ~0.5 ~0.5 run particle minecraft:dust{color:[0.65,0.41,0.94],scale:1.2} ~ ~ ~ 0.3 0.3 0.3 0 14 force",
    "execute align xyz positioned ~0.5 ~0.5 ~0.5 run playsound zy:sigilite.find block @a ~ ~ ~ 0.8 1"])
wj(f"{D}/powers/sigilite.json", {
    "type": "apoli:multiple",
    "name": jtxt("zy.power.sigilite.name", "§dSigilite Sense"),
    "description": jtxt("zy.power.sigilite.desc", "§7Deepslate ores hide shards of crystallised network memory. Only you can pull them out."),
    "badges": [{"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/info.png",
                "fallback": "origins:textures/gui/badge/isaacfanta/info.png",
                "text": jtxt("zy.badge.sigilite", "§d§lSIGILITE\n§fDeepslate ore §8→ §78 % shard (modded deepslate ores too)\n§fAmethyst cluster §8→ §78 %\n§fAncient debris §8→ §71 shard, 50 % a second\n§fUse §8→ §7crafts and upgrades the Link Emitter")}],
    "ores": {"type": "apoli:action_on_block_break", "only_when_harvested": True,
             "block_condition": {"type": "apoli:in_tag", "tag": "zy:sigilite_sources"},
             "block_action": {"type": "apoli:execute_command", "command": "function zy:sigilite/ore"}},
    "debris": {"type": "apoli:action_on_block_break", "only_when_harvested": True,
               "block_condition": {"type": "apoli:block", "block": "minecraft:ancient_debris"},
               "block_action": {"type": "apoli:execute_command", "command": "function zy:sigilite/debris"}},
})
L("zy.power.sigilite.name", "§dSigilite Sense", "§dSens de la Sigilite")
L("zy.power.sigilite.desc", "§7Deepslate ores hide shards of crystallised network memory. Only you can pull them out.",
  "§7Les minerais de deepslate cachent des éclats de mémoire de réseau cristallisée. Toi seul peux les en extraire.")
L("zy.badge.sigilite",
  "§d§lSIGILITE\n§fDeepslate ore §8→ §78 % shard (modded deepslate ores too)\n§fAmethyst cluster §8→ §78 %\n§fAncient debris §8→ §71 shard, 50 % a second\n§fUse §8→ §7crafts and upgrades the Link Emitter",
  "§d§lSIGILITE\n§fMinerai de deepslate §8→ §78 % d'éclat (minerais moddés inclus)\n§fGrappe d'améthyste §8→ §78 %\n§fDébris antiques §8→ §71 éclat, 50 % un second\n§fUsage §8→ §7fabrique et améliore l'Émetteur de liaison")

# ======================================================================= DP: recipes
def emitter_result(t, cmd, full=False):
    comp = {"minecraft:custom_model_data": cmd,
            # recipe results need text components as JSON strings (1.21.1)
            "minecraft:item_name": json.dumps({"translate": f"zy.item.emitter.{t}", "fallback": EN[f"zy.item.emitter.{t}"]}, ensure_ascii=False),
            "minecraft:lore": [json.dumps(x, ensure_ascii=False) for x in lore_lines((f"zy.item.emitter.{t}.l1", "aqua"), ("zy.item.emitter.l2", "gray"), ("zy.item.emitter.l3", "dark_gray"))],
            "minecraft:rarity": ["common", "uncommon", "rare", "epic"][t - 1],
            "minecraft:enchantment_glint_override": False}
    if full: comp["minecraft:custom_data"] = "{zy:{emitter:1}}"
    return {"id": "minecraft:warped_fungus_on_a_stick", "count": 1, "components": comp}
SH = {"item": "minecraft:debug_stick"}
wj(f"{D}/recipe/emitter_1.json", {"type": "minecraft:crafting_shaped", "category": "equipment",
    "pattern": ["SAS", "IWI", " I "],
    "key": {"S": SH, "A": {"item": "minecraft:amethyst_shard"}, "I": {"item": "minecraft:iron_ingot"},
            "W": {"item": "minecraft:warped_fungus_on_a_stick"}},
    "result": emitter_result(1, 7311, full=True)})
for t, cmd, add, tpl in ((2, 7312, "minecraft:gold_block", SH), (3, 7313, "minecraft:diamond", SH),
                         (4, 7314, "minecraft:netherite_ingot", {"item": "minecraft:netherite_upgrade_smithing_template"})):
    wj(f"{D}/recipe/emitter_{t}.json", {"type": "minecraft:smithing_transform", "template": tpl,
        "base": {"item": "minecraft:warped_fungus_on_a_stick"}, "addition": {"item": add},
        "result": emitter_result(t, cmd)})
# Mk IV also needs Sigilite: a "tuned" netherite template is not possible with item-id recipes,
# so Mk III → Mk IV costs the vanilla template + ingot (same as netherite gear); Mk II/III cost a shard each.
wj(f"{D}/advancement/zyon/sigilite.json", {
    "display": {"icon": {"id": "minecraft:debug_stick", "components": {"minecraft:custom_model_data": 7300, "minecraft:enchantment_glint_override": False}},
                "title": jtxt("zy.adv.sigilite.t", "Crystallised Memory"),
                "description": jtxt("zy.adv.sigilite.d", "Pull a Sigilite shard out of the deep. Link Emitter recipes unlocked."),
                "frame": "task", "show_toast": True, "announce_to_chat": False, "hidden": False},
    "criteria": {"shard": {"trigger": "minecraft:inventory_changed", "conditions": {"items": [
        {"items": "minecraft:debug_stick", "predicates": {"minecraft:custom_data": "{zy:{shard:1}}"}}]}}},
    "rewards": {"recipes": ["zy:emitter_1", "zy:emitter_2", "zy:emitter_3", "zy:emitter_4"]},
    "parent": "zy:zyon/root"})
L("zy.adv.sigilite.t", "Crystallised Memory", "Mémoire cristallisée")
L("zy.adv.sigilite.d", "Pull a Sigilite shard out of the deep. Link Emitter recipes unlocked.",
  "Extrais un éclat de Sigilite des profondeurs. Recettes de l'Émetteur de liaison débloquées.")

# ======================================================================= DP: emitter functions
F = f"{D}/function/emitter"
tier_lines = ["scoreboard players set @s zy.etier 0"]
for t, cmd, *_ in TIERS:
    tier_lines.append(f"execute if items entity @s weapon.offhand minecraft:warped_fungus_on_a_stick[minecraft:custom_model_data={cmd},minecraft:custom_data~{{zy:{{emitter:1}}}}] run scoreboard players set @s zy.etier {t}")
wf(f"{F}/tier.mcfunction", tier_lines)
stats = []
for t, cmd, metal, mx, rec, rng, cost, col in TIERS:
    stats += [f"execute if score @s zy.etier matches {t} run scoreboard players set #emax zy.tmp {mx}",
              f"execute if score @s zy.etier matches {t} run scoreboard players set #erec zy.tmp {rec}",
              f"execute if score @s zy.etier matches {t} run scoreboard players set #erng zy.tmp {rng * 2}",
              f"execute if score @s zy.etier matches {t} run scoreboard players set #ecost zy.tmp {cost}"]
wf(f"{F}/tick.mcfunction", [
    "# per ZyoN player, every tick (core/tick)",
    "function zy:emitter/tier",
    "execute if score @s zy.etier matches 0 run return run function zy:emitter/none",
    *stats,
    "execute unless score @s zy.epk matches 0.. run scoreboard players operation @s zy.epk = #emax zy.tmp",
    "execute if score @s zy.epk > #emax zy.tmp run scoreboard players operation @s zy.epk = #emax zy.tmp",
    "execute if score @s zy.epk < #emax zy.tmp run function zy:emitter/recharge",
    "execute if score @s zy.use matches 1.. run function zy:emitter/try",
    "scoreboard players set @s zy.use 0",
    "function zy:emitter/ui"])
wf(f"{F}/none.mcfunction", [
    "scoreboard players set @s zy.use 0",
    "scoreboard players set #eui zy.tmp 0",
    "execute unless score @s zy.qemit = #eui zy.tmp run function zy:emitter/ui_push"])
wf(f"{F}/recharge.mcfunction", [
    "scoreboard players add @s zy.ecd 1",
    "execute if score @s zy.ecd >= #erec zy.tmp run function zy:emitter/gain"])
wf(f"{F}/gain.mcfunction", [
    "scoreboard players add @s zy.epk 1",
    "scoreboard players set @s zy.ecd 0",
    "playsound zy:emitter.ready player @s ~ ~ ~ 0.35 1.2"])
wf(f"{F}/try.mcfunction", [
    "tag @s add zy.cur",
    "execute unless score @s zy.charge matches 1.. run return run function zy:emitter/deny_charge",
    "execute unless score @s zy.epk matches 1.. run return run function zy:emitter/deny_empty",
    "execute if score @s zy.food matches ..6 run return run function zy:emitter/deny_flux",
    "scoreboard players remove @s zy.epk 1",
    "scoreboard players operation @s zy.cost += #ecost zy.tmp",
    "function zy:emitter/fire",
    "tag @s remove zy.cur"])
for n, note in (("deny_charge", 90), ("deny_empty", 91), ("deny_flux", 92)):
    wf(f"{F}/{n}.mcfunction", [
        f"scoreboard players set @s zy.note {note}",
        "scoreboard players set @s zy.msg 40",
        "playsound zy:seal.resist player @s ~ ~ ~ 0.5 1.4",
        "tag @s remove zy.cur"])
wf(f"{F}/fire.mcfunction", [
    "scoreboard players operation #po zy.tmp = @s zy.id",
    "scoreboard players operation #pm zy.tmp = @s zy.cmode",
    "scoreboard players operation #pr zy.tmp = #erng zy.tmp",
    "scoreboard players set @s zy.charge 0",
    "execute anchored eyes positioned ^-0.25 ^-0.15 ^0.6 summon minecraft:item_display run function zy:emitter/packet_init",
    "playsound zy:emitter.fire player @a ~ ~ ~ 0.9 1",
    "function zy:hud/state"])
COL_SEAL, COL_SHAT = 0x73F2FF, 0xFF9628
wf(f"{F}/packet_init.mcfunction", [
    "tag @s add zy.pkt",
    "scoreboard players operation @s zy.owner = #po zy.tmp",
    "scoreboard players operation @s zy.cmode = #pm zy.tmp",
    "scoreboard players operation @s zy.pstep = #pr zy.tmp",
    "tp @s ~ ~ ~ ~ ~",
    'data merge entity @s {billboard:"center",teleport_duration:1,view_range:0.6f,brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f]}}',
    f'execute if score @s zy.cmode matches 2 run data modify entity @s item set value {{id:"minecraft:tipped_arrow",count:1,components:{{"minecraft:custom_model_data":7320,"minecraft:potion_contents":{{custom_color:{COL_SHAT}}}}}}}',
    f'execute unless score @s zy.cmode matches 2 run data modify entity @s item set value {{id:"minecraft:tipped_arrow",count:1,components:{{"minecraft:custom_model_data":7320,"minecraft:potion_contents":{{custom_color:{COL_SEAL}}}}}}}'])
wf(f"{F}/packet_tick.mcfunction", [
    "# 1 block / tick in two 0.5-block steps",
    "function zy:emitter/packet_step",
    "execute if entity @s[tag=zy.pkt] at @s run function zy:emitter/packet_step",
    "execute if entity @s[tag=zy.pkt] if score @s zy.cmode matches 2 at @s run particle minecraft:dust{color:[1.0,0.59,0.16],scale:0.7} ~ ~ ~ 0.05 0.05 0.05 0 2",
    "execute if entity @s[tag=zy.pkt] unless score @s zy.cmode matches 2 at @s run particle minecraft:dust{color:[0.45,0.95,1.0],scale:0.7} ~ ~ ~ 0.05 0.05 0.05 0 2"])
wf(f"{F}/packet_step.mcfunction", [
    "tp @s ^ ^ ^0.5",
    "scoreboard players remove @s zy.pstep 1",
    "execute at @s unless block ~ ~ ~ #zy:packet_pass run return run function zy:emitter/packet_fizzle",
    "scoreboard players operation #po zy.tmp = @s zy.owner",
    "execute at @s positioned ~-0.5 ~-0.5 ~-0.5 as @e[dx=0,dy=0,dz=0,type=!#zy:inert,tag=!zy.pkt] unless score @s zy.id = #po zy.tmp unless entity @s[gamemode=spectator] run tag @s add zy.pcand",
    "execute if entity @e[tag=zy.pcand,limit=1] at @s run return run function zy:emitter/packet_hit",
    "execute if score @s zy.pstep matches ..0 at @s run function zy:emitter/packet_fizzle"])
wf(f"{F}/packet_fizzle.mcfunction", [
    "particle minecraft:dust{color:[0.65,0.41,0.94],scale:0.8} ~ ~ ~ 0.15 0.15 0.15 0 8",
    "playsound zy:ui.drop player @a ~ ~ ~ 0.5 1.6",
    "tag @s remove zy.pkt",
    "kill @s"])
wf(f"{F}/packet_hit.mcfunction", [
    "tag @e[tag=zy.pcand,sort=nearest,limit=1] add zy.ptgt",
    "tag @e[tag=zy.pcand] remove zy.pcand",
    "scoreboard players operation #po zy.tmp = @s zy.owner",
    "scoreboard players operation #pm zy.tmp = @s zy.cmode",
    "execute as @a[tag=zy.z] if score @s zy.id = #po zy.tmp run function zy:emitter/owner_hit",
    "particle minecraft:flash ~ ~ ~ 0 0 0 0 1",
    "playsound zy:emitter.hit player @a ~ ~ ~ 0.9 1",
    "tag @s remove zy.pkt",
    "kill @s"])
wf(f"{F}/owner_hit.mcfunction", [
    "# the Apoli power zy:emitter_hit applies the seal next (it can mount rings on players)",
    "scoreboard players set @s zy.ehit 1",
    "scoreboard players set @s zy.charge 2",
    "scoreboard players operation @s zy.cmode = #pm zy.tmp"])
wf(f"{F}/apply.mcfunction", [
    "scoreboard players set @s zy.ehit 0",
    "tag @e[tag=zy.ptgt] add zy.tgt",
    "tag @e[tag=zy.ptgt] remove zy.ptgt",
    "execute if entity @e[tag=zy.tgt,limit=1] run function zy:seal/touch",
    "execute unless entity @e[tag=zy.tgt,limit=1] run scoreboard players set @s zy.charge 0"])
# HUD: value = max*100 + packets*10 + recharge step (0-9)
wf(f"{F}/ui.mcfunction", [
    "scoreboard players operation #eui zy.tmp = #emax zy.tmp",
    "scoreboard players operation #eui zy.tmp *= #10 zy.tmp",
    "scoreboard players operation #eui zy.tmp += @s zy.epk",
    "scoreboard players operation #eui zy.tmp *= #10 zy.tmp",
    "scoreboard players operation #ef zy.tmp = @s zy.ecd",
    "scoreboard players operation #ef zy.tmp *= #10 zy.tmp",
    "scoreboard players operation #ef zy.tmp /= #erec zy.tmp",
    "execute if score @s zy.epk >= #emax zy.tmp run scoreboard players set #ef zy.tmp 0",
    "scoreboard players operation #eui zy.tmp += #ef zy.tmp",
    "execute unless score @s zy.view matches 1.. run scoreboard players set #eui zy.tmp 0",
    "execute unless score @s zy.qemit = #eui zy.tmp run function zy:emitter/ui_push"])
wf(f"{F}/ui_push.mcfunction", [
    "scoreboard players operation @s zy.qemit = #eui zy.tmp",
    "apoli:resource operation @s zy:emitter_ui = #eui zy.tmp"])

# ======================================================================= DP: emitter power (hit + HUD + description)
touch = json.load(open(f"{D}/powers/touch.json", encoding="utf-8"))
mount_steps = [a for a in touch["bientity_action"]["actions"] if a.get("type") == "apoli:actor_action"][0]["action"]["actions"]
mount_steps = [a for a in mount_steps if not (a.get("type") == "apoli:execute_command" and "seal/touch" in a.get("command", ""))]
mount_steps = [a for a in mount_steps if json.dumps(a).count("spawn_particles") == 0 or a.get("type") != "apoli:selector_action" or "mounthost" in json.dumps(a)]

def pip_canvas(max_n, k):
    """96x96 frame: vertical column of max_n diamonds at x=14, k filled from the bottom."""
    im = Image.new("RGBA", (96, 96), (0, 0, 0, 0)); p = im.load()
    for i in range(max_n):
        cy = int(round(48 + ((max_n - 1) / 2 - i) * 6)); cx = 14
        filled = i < k
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                if abs(dx) + abs(dy) <= 2:
                    edge = abs(dx) + abs(dy) == 2
                    if filled: p[cx + dx, cy + dy] = (255, 255, 255, 255 if not edge else 200)
                    elif edge: p[cx + dx, cy + dy] = (220, 220, 220, 110)
    return im
TEXH = os.path.join(R, "textures", "gui", "hud", "chrono")
strip = Image.new("RGBA", (96, 96 * 25), (0, 0, 0, 0))
for mx in range(2, 5):
    for k in range(0, mx + 1):
        strip.alpha_composite(pip_canvas(mx, k), (0, 96 * (mx * 5 + k)))
strip.save(os.path.join(TEXH, "emit_pips.png"))
one = Image.new("RGBA", (96, 96), (0, 0, 0, 0)); p = one.load()
for dy in range(-2, 3):
    for dx in range(-2, 3):
        if abs(dx) + abs(dy) <= 2: p[14 + dx, 48 + dy] = (255, 255, 255, 255)
one.save(os.path.join(TEXH, "emit_pip.png"))

RES = "resource(zy:emitter_ui)"
MX = f"floor({RES} / 100)"; PK = f"(floor({RES} / 10) - 10 * floor({RES} / 100))"; FRM = f"({RES} - 10 * floor({RES} / 10))"
cond = {"type": "apoli:and", "conditions": [
    {"type": "apoli:resource", "resource": "zy:hud/view", "comparison": ">=", "compare_to": 1},
    {"type": "apoli:resource", "resource": "zy:emitter_ui", "comparison": ">", "compare_to": 0}]}
base_ov = {"draw_mode": "texture", "draw_phase": "below_hud", "hide_with_hud": True, "visible_in_third_person": False,
           "anchor": "center", "x": 0, "width": 96, "height": 96, "u": 0, "region_width": 96, "region_height": 96,
           "red": 0.75, "green": 0.55, "blue": 1.0, "condition": cond}
ov_pips = dict(base_ov, texture="zy:textures/gui/hud/chrono/emit_pips.png", y=0, v=f"({MX} * 5 + {PK}) * 96",
               texture_width=96, texture_height=96 * 25, strength=1.0)
ov_next = dict(base_ov, texture="zy:textures/gui/hud/chrono/emit_pip.png", v=0, texture_width=96, texture_height=96,
               y=f"(({MX} - 1) / 2 - {PK}) * 6", strength=f"0.15 + 0.06 * {FRM}")
power = {
    "type": "apoli:multiple",
    "name": jtxt("zy.power.emitter.name", "§bLink Emitter"),
    "description": jtxt("zy.power.emitter.desc", ""),
    "badges": [
        {"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/key.png", "fallback": "origins:textures/gui/badge/isaacfanta/active.png",
         "text": jtxt("zy.badge.emitter.use", "")},
        {"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/tier.png", "fallback": "origins:textures/gui/badge/isaacfanta/star.png",
         "text": jtxt("zy.badge.emitter.tiers", "")},
        {"type": "origins:tooltip", "sprite": "zy:textures/gui/badge/cost.png", "fallback": "origins:textures/gui/badge/isaacfanta/recipe.png",
         "text": jtxt("zy.badge.emitter.craft", "")}],
    "hit": {"type": "apoli:action_over_time", "interval": 1,
            "condition": {"type": "apoli:scoreboard", "objective": "zy.ehit", "comparison": ">=", "compare_to": 1},
            "entity_action": {"type": "apoli:and", "actions": [
                {"type": "apoli:execute_command", "command": "function zy:emitter/apply"}, *mount_steps]}},
    "ui": {"type": "apoli:resource", "min": 0, "max": 999, "start_value": 0, "hud_render": {"should_render": False}},
    "draw": {"type": "apoli:overlay", "overlays": [ov_pips, ov_next]},
}
# the HUD resource id is zy:emitter_ui
L("zy.power.emitter.name", "§bLink Emitter", "§bÉmetteur de liaison")
L("zy.power.emitter.desc",
  "§7An off-hand focus forged from Sigilite. It throws your armed seal a few blocks away: §fno damage§7, only reach. Contact sealing stays free.",
  "§7Un focus de main secondaire forgé en Sigilite. Il projette ton sceau armé à quelques blocs : §faucun dégât§7, seulement de la portée. Sceller au contact reste gratuit.")
L("zy.badge.emitter.use",
  "§b§lUSE\n§fEmitter in the off-hand\n§fCharge your hand §8→ §7right-click the air\n§fThe packet §8→ §7seals (or shatters) the first being it touches\n§fAlready sealed §8→ §7refreshed at range\n§fCost §8→ §71 packet + Flux\n§fPackets §8→ §7diamonds left of the crosshair, refill over time",
  "§b§lUTILISATION\n§fÉmetteur en main secondaire\n§fCharge ta main §8→ §7clic droit dans le vide\n§fLe paquet §8→ §7scelle (ou brise) le premier être touché\n§fDéjà scellé §8→ §7régénéré à distance\n§fCoût §8→ §71 paquet + Flux\n§fPaquets §8→ §7losanges à gauche du réticule, se rechargent")
tier_en = "\n".join(f"§fMk {ROMAN[t]} §8({m}) §8→ §7{mx} packets · {rg} blocks · {rc // 20} s · {c / 10:g} Flux" for t, _, m, mx, rc, rg, c, _ in TIERS)
tier_fr = "\n".join(f"§fMk {ROMAN[t]} §8({METAL_FR[m]}) §8→ §7{mx} paquets · {rg} blocs · {rc // 20} s · {c / 10:g} Flux" for t, _, m, mx, rc, rg, c, _ in TIERS)
L("zy.badge.emitter.tiers", "§e§lTIERS\n" + tier_en, "§e§lPALIERS\n" + tier_fr)
L("zy.badge.emitter.craft",
  "§d§lFORGE\n§fMk I §8→ §7crafting table: 2 Sigilite, amethyst, 3 iron, warped fungus on a stick\n§fMk II §8→ §7smithing: Sigilite + Mk I + gold block\n§fMk III §8→ §7smithing: Sigilite + Mk II + diamond\n§fMk IV §8→ §7smithing: netherite template + Mk III + netherite ingot",
  "§d§lFORGE\n§fMk I §8→ §7établi : 2 Sigilite, améthyste, 3 fer, champignon biscornu sur un bâton\n§fMk II §8→ §7forge : Sigilite + Mk I + bloc d'or\n§fMk III §8→ §7forge : Sigilite + Mk II + diamant\n§fMk IV §8→ §7forge : modèle netherite + Mk III + lingot de netherite")
for k in ("zy.power.emitter.desc", "zy.badge.emitter.use", "zy.badge.emitter.tiers", "zy.badge.emitter.craft"):
    pass
power["description"]["fallback"] = EN["zy.power.emitter.desc"]
for b, k in zip(power["badges"], ("zy.badge.emitter.use", "zy.badge.emitter.tiers", "zy.badge.emitter.craft")):
    b["text"]["fallback"] = EN[k]
wj(f"{D}/powers/emitter.json", power)

# ======================================================================= DP: close-range doctrine
wj(f"{D}/powers/close_range.json", {
    "type": "apoli:modify_damage_dealt",
    "name": jtxt("zy.power.close.name", "§cShort Signal"),
    "description": jtxt("zy.power.close.desc", ""),
    "damage_condition": {"type": "apoli:and", "conditions": [
        {"type": "apoli:in_tag", "tag": "zy:ranged_or_spell"},
        {"type": "apoli:in_tag", "tag": "zy:seal", "inverted": True}]},
    "modifier": {"operation": "multiply_total_multiplicative", "value": -0.4}})
L("zy.power.close.name", "§cShort Signal", "§cSignal court")
L("zy.power.close.desc",
  "§7Your signal frays with distance. §fArrows, tridents, thrown weapons and spells §7(vanilla or modded) deal §c40 % less damage§7. Get close: the network is woven by touch.",
  "§7Ton signal s'effiloche avec la distance. §fFlèches, tridents, armes lancées et sorts §7(vanilla ou moddés) infligent §c40 % de dégâts en moins§7. Approche-toi : le réseau se tisse au contact.")
cr = json.load(open(f"{D}/powers/close_range.json", encoding="utf-8")); cr["description"]["fallback"] = EN["zy.power.close.desc"]
wj(f"{D}/powers/close_range.json", cr)

# ======================================================================= DP: messages (top text) for notes 90-92
MSG = {90: ("zy.hud.note.msg.emit_charge", "CHARGE YOUR HAND FIRST", "CHARGE D'ABORD TA MAIN"),
       91: ("zy.hud.note.msg.emit_empty", "NO PACKET LEFT · RECHARGING", "PLUS DE PAQUET · RECHARGE"),
       92: ("zy.hud.note.msg.emit_flux", "FLUX TOO LOW TO EMIT", "FLUX TROP BASSE POUR ÉMETTRE")}
tp = f"{D}/powers/hud/text.json"; tj = json.load(open(tp, encoding="utf-8"))
entries = tj["entity_action"]["actions"][0]["text"]
entries[:] = [e for e in entries if "emit_" not in json.dumps(e)]
for note, (k, en, fr) in MSG.items():
    L(k, en, fr)
    entries.append({"text": {"translate": k, "fallback": en, "color": "#ff5a5a", "font": "zy:term"},
                    "condition": {"type": "apoli:and", "conditions": [
                        {"type": "apoli:scoreboard", "objective": "zy.note", "comparison": "==", "compare_to": note},
                        {"type": "apoli:scoreboard", "objective": "zy.msg", "comparison": ">=", "compare_to": 1},
                        {"type": "apoli:scoreboard", "objective": "zy.con", "comparison": "<=", "compare_to": 0}]}})
wj(tp, tj)

# ======================================================================= DP: hooks (load, tick, origin)
def ensure_line(path, after, line):
    s = open(path, encoding="utf-8").read()
    if line in s: return
    assert after in s, (path, after)
    s = s.replace(after, after + "\n" + line, 1); open(path, "w", encoding="utf-8", newline="\n").write(s)
lp = f"{D}/function/load.mcfunction"
for obj in ("zy.etier dummy", "zy.epk dummy", "zy.ecd dummy", "zy.ehit dummy", "zy.pstep dummy", "zy.qemit dummy",
            "zy.use minecraft.used:minecraft.warped_fungus_on_a_stick"):
    ensure_line(lp, "scoreboard objectives add zy.hrdy dummy", f"scoreboard objectives add {obj}")
for w in ("wipe_all", "wipe_op"):
    p = f"{D}/function/origin/{w}.mcfunction"; s = open(p, encoding="utf-8").read()
    add = "".join(f"scoreboard players reset @s {o}\n" for o in ("zy.etier", "zy.epk", "zy.ecd", "zy.ehit", "zy.qemit", "zy.use") if f"reset @s {o}\n" not in s)
    open(p, "w", encoding="utf-8", newline="\n").write(s + add)
ensure_line(f"{D}/function/core/tick.mcfunction", "function zy:hud/chrono", "function zy:emitter/tick")
ensure_line(f"{D}/function/tick.mcfunction", "execute as @e[type=item_display,tag=zy.ring] run function zy:ring/follow",
            "execute as @e[type=item_display,tag=zy.pkt] at @s run function zy:emitter/packet_tick")
op = f"{D}/origins/zyon.json"; o = json.load(open(op, encoding="utf-8"))
for pw in ("zy:emitter", "zy:sigilite", "zy:close_range"):
    if pw not in o["powers"]: o["powers"].insert(o["powers"].index("zy:pulse") + 1, pw)
wj(op, o)

# ======================================================================= RP: item models + textures
MI = os.path.join(RA, "minecraft", "models", "item")
wj(f"{MI}/debug_stick.json", {"parent": "minecraft:item/handheld", "textures": {"layer0": "minecraft:item/stick"},
    "overrides": [{"predicate": {"custom_model_data": 7300}, "model": "zy:item/sigilite_shard"}]})
wj(f"{MI}/warped_fungus_on_a_stick.json", {"parent": "minecraft:item/handheld_rod",
    "textures": {"layer0": "minecraft:item/warped_fungus_on_a_stick"},
    "overrides": [{"predicate": {"custom_model_data": cmd}, "model": f"zy:item/emitter/mk{t}"} for t, cmd, *_ in TIERS]})
ta = json.load(open(f"{MI}/tipped_arrow.json", encoding="utf-8"))
ta["overrides"] = [x for x in ta["overrides"] if x["predicate"]["custom_model_data"] != 7320]
ta["overrides"].append({"predicate": {"custom_model_data": 7320}, "model": "zy:item/packet"})
ta["overrides"].sort(key=lambda x: x["predicate"]["custom_model_data"]); wj(f"{MI}/tipped_arrow.json", ta)

TI = os.path.join(R, "textures", "item"); os.makedirs(os.path.join(TI, "emitter"), exist_ok=True)
VIOLET = (165, 105, 240)

def shard_frames():
    # 16x16 crystal cluster, 4 shimmer frames
    shape = ["................", "..........#.....", ".........##.....", "....#....###....", "...##...####....",
             "...###..####....", "...####.####..#.", "....###.####.##.", "....###..###.##.", ".....##..###.#..",
             ".....##...##.#..", "......#...####..", "......##..###...", ".......#######..", "........#####...", "................"]
    frames = []
    for f in range(4):
        im = Image.new("RGBA", (16, 16), (0, 0, 0, 0)); p = im.load()
        for y, row in enumerate(shape):
            for x, c in enumerate(row):
                if c != "#": continue
                edge = any(not (0 <= x + dx < 16 and 0 <= y + dy < 16) or shape[y + dy][x + dx] != "#" for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                shade = 0.55 + 0.45 * (1 - y / 16)
                band = ((x + y + f * 4) % 16) < 2
                if edge: col = (60, 30, 110)
                elif band: col = (240, 225, 255)
                else: col = tuple(int(c * shade) for c in VIOLET)
                p[x, y] = col + (255,)
        frames.append(im)
    s = Image.new("RGBA", (16, 64)); [s.paste(fr, (0, 16 * i)) for i, fr in enumerate(frames)]
    return s
shard_frames().save(os.path.join(TI, "sigilite_shard.png"))
json.dump({"animation": {"frametime": 4, "interpolate": True}}, open(os.path.join(TI, "sigilite_shard.png.mcmeta"), "w"), indent=2)
wj(f"{R}/models/item/sigilite_shard.json", {"parent": "minecraft:item/generated", "textures": {"layer0": "zy:item/sigilite_shard"}})

# emitter body textures: 16x16 palette sheet per tier
METALS = {1: [(90, 92, 98), (150, 154, 162), (205, 208, 214), (240, 242, 245)],
          2: [(120, 80, 20), (200, 150, 40), (245, 205, 80), (255, 240, 170)],
          3: [(20, 90, 95), (45, 170, 175), (110, 230, 225), (210, 255, 250)],
          4: [(30, 26, 30), (60, 52, 58), (95, 85, 92), (150, 135, 145)]}
for t in range(1, 5):
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 255)); p = im.load(); m = METALS[t]
    for y in range(16):
        for x in range(16):
            if x < 4:  # grip: dark wrapped leather with metal bands
                c = (48, 36, 40) if (y % 4) else m[1]
                if (x + y) % 3 == 0 and y % 4: c = (64, 48, 52)
            elif x < 8:  # frame metal, vertical gradient
                c = m[min(3, (15 - y) // 4)]
                if x == 4 or y in (0, 15): c = m[0]
            elif x < 12:  # accent: sigilite inlay
                c = VIOLET if (y % 3) else (220, 200, 255)
                if t == 4: c = (200, 120, 255) if (y % 3) else (255, 230, 255)
            else:  # dark rim
                c = tuple(int(v * 0.6) for v in m[1])
            p[x, y] = c + (255,)
    im.save(os.path.join(TI, "emitter", f"body_mk{t}.png"))
# core: animated sigil (8 frames) – rotating rhombus with pulse
core = Image.new("RGBA", (16, 128), (0, 0, 0, 0)); cp = core.load()
for f in range(8):
    a = f * math.pi / 8; pulse = 0.6 + 0.4 * math.sin(f * math.pi / 4)
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            rx = dx * math.cos(a) - dy * math.sin(a); ry = dx * math.sin(a) + dy * math.cos(a)
            d = abs(rx) + abs(ry); r = math.hypot(dx, dy)
            base = (110, 60, 190)
            if d < 3.2: col = (255, 240, 255)
            elif abs(d - 5.6) < 0.8: col = tuple(min(255, int(c * (1.2 + pulse))) for c in VIOLET)
            else: col = tuple(int(c * (0.55 + 0.25 * pulse) * max(0.4, 1 - r / 14)) for c in base)
            cp[x, f * 16 + y] = col + (255,)
core.save(os.path.join(TI, "emitter", "core.png"))
json.dump({"animation": {"frametime": 2, "interpolate": True}}, open(os.path.join(TI, "emitter", "core.png.mcmeta"), "w"), indent=2)

def box(fr, to, uvmap, tex="#body", rot=None):
    faces = {}
    for face, uv in uvmap.items():
        faces[face] = {"uv": uv, "texture": tex}
    e = {"from": fr, "to": to, "faces": faces}
    if rot: e["rotation"] = rot
    return e
ALL = lambda uv: {f: uv for f in ("north", "south", "east", "west", "up", "down")}
def emitter_model(t):
    els = [
        box([7, 0, 7], [9, 7, 9], ALL([0, 0, 2, 7])),                         # grip
        box([6.5, 6.5, 6.5], [9.5, 8, 9.5], ALL([4, 0, 7, 2])),               # collar
        box([7.25, 8, 7.25], [8.75, 9.5, 8.75], ALL([8, 0, 10, 2])),          # sigilite neck
        # ring frame (square, 45° around Z so it reads as a diamond)
        box([4, 12, 7.25], [12, 13, 8.75], ALL([4, 2, 8, 3]), rot={"angle": 45, "axis": "z", "origin": [8, 12.5, 8]}),
        box([4, 12, 7.25], [12, 13, 8.75], ALL([4, 2, 8, 3]), rot={"angle": -45, "axis": "z", "origin": [8, 12.5, 8]}),
        box([7, 8.5, 7.5], [9, 16.5, 8.5], ALL([12, 0, 14, 8])),              # vertical spine (rim colour)
        box([6.5, 11, 6.5], [9.5, 14, 9.5], ALL([0, 0, 16, 16]), tex="#core"),  # floating core
    ]
    if t >= 3:
        els.append(box([3, 12, 7.5], [4, 13, 8.5], ALL([8, 4, 9, 5])))
        els.append(box([12, 12, 7.5], [13, 13, 8.5], ALL([8, 4, 9, 5])))
    if t == 4:
        els.append(box([7.5, 16.5, 7.5], [8.5, 18, 8.5], ALL([8, 6, 9, 8])))
        els.append(box([7.5, 7, 6], [8.5, 8, 10], ALL([8, 9, 9, 13])))
    return {"credit": "ZyoN", "textures": {"body": f"zy:item/emitter/body_mk{t}", "core": "zy:item/emitter/core", "particle": f"zy:item/emitter/body_mk{t}"},
            "elements": els, "gui_light": "side",
            "display": {
                "thirdperson_righthand": {"rotation": [0, 0, 0], "translation": [0, 2.5, 1.5], "scale": [0.6, 0.6, 0.6]},
                "thirdperson_lefthand": {"rotation": [0, 0, 0], "translation": [0, 2.5, 1.5], "scale": [0.6, 0.6, 0.6]},
                "firstperson_righthand": {"rotation": [0, -25, 10], "translation": [1, 1.5, 0], "scale": [0.55, 0.55, 0.55]},
                "firstperson_lefthand": {"rotation": [0, -25, -10], "translation": [1, 1.5, 0], "scale": [0.55, 0.55, 0.55]},
                "gui": {"rotation": [20, -35, 0], "translation": [0, -1, 0], "scale": [0.8, 0.8, 0.8]},
                "ground": {"rotation": [0, 0, 0], "translation": [0, 2, 0], "scale": [0.45, 0.45, 0.45]},
                "fixed": {"rotation": [0, 180, 0], "translation": [0, 0, 0], "scale": [0.8, 0.8, 0.8]},
                "head": {"rotation": [0, 0, 0], "translation": [0, 10, 0], "scale": [0.8, 0.8, 0.8]}}}
for t in range(1, 5):
    wj(f"{R}/models/item/emitter/mk{t}.json", emitter_model(t))

# packet (billboarded item_display, tinted)
pk = Image.new("RGBA", (16, 96), (0, 0, 0, 0)); pp = pk.load()
for f in range(6):
    a = f * math.pi / 6
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5; r = math.hypot(dx, dy)
            rx = dx * math.cos(a) - dy * math.sin(a); ry = dx * math.sin(a) + dy * math.cos(a)
            dia = abs(rx) + abs(ry)
            al = 0
            if r < 2.2: al = 255
            elif abs(dia - 5) < 0.7: al = 230
            elif r < 7.5: al = int(90 * (1 - r / 7.5))
            if al: pp[x, f * 16 + y] = (255, 255, 255, al)
pk.save(os.path.join(TI, "packet.png"))
json.dump({"animation": {"frametime": 1}}, open(os.path.join(TI, "packet.png.mcmeta"), "w"), indent=2)
wj(f"{R}/models/item/packet.json", {"textures": {"p": "zy:item/packet", "particle": "zy:item/packet"},
    "elements": [{"from": [0, 0, 8], "to": [16, 16, 8], "shade": False,
                  "faces": {"north": {"uv": [0, 0, 16, 16], "texture": "#p", "tintindex": 0},
                            "south": {"uv": [0, 0, 16, 16], "texture": "#p", "tintindex": 0}}}],
    "display": {"fixed": {"rotation": [0, 180, 0], "scale": [1, 1, 1]}, "gui": {"scale": [1, 1, 1]}}})

# ======================================================================= RP: sounds.json entries
sp = f"{R}/sounds.json"; sj = json.load(open(sp, encoding="utf-8"))
for ev, f, vol in (("emitter.fire", "emitter_fire", 0.9), ("emitter.ready", "emitter_ready", 0.6),
                   ("emitter.hit", "emitter_hit", 0.9), ("sigilite.find", "sigilite_find", 0.8)):
    sj[ev] = {"sounds": [{"name": f"zy:{f}", "volume": vol, "pitch": 1.0}]}
wj(sp, sj)

# ======================================================================= lang
for lang, D_ in (("en_us", EN), ("fr_fr", FR)):
    p = f"{R}/lang/{lang}.json"; d = json.load(open(p, encoding="utf-8")); d.update(D_); wj(p, d)
print("ok", len(EN), "lang keys")
