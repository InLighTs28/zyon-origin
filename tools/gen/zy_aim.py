# ZyoN — aiming goes through see-through blocks (run AFTER zy_prints.py, before zy_check.py; re-runnable).
# Every ZyoN ray now passes the blocks of #zy:see_through (grass, flowers, ferns, bushes, thin snow, carpets, torches,
# glass and panes, leaves, fences and bars, ladders, vines, cobwebs, crops...) and still stops on full opaque blocks:
#  * link/step  — Emitter in main hand: tuning gauges, network card (V), PvP hacking;
#  * aim/step   — the shatter aim (charged hand);
#  * #zy:packet_pass — the off-hand launcher's packets;
#  * Remote Contact (augment): Apoli's raycast stopped on any block outline (its shape_type collider / outline / visual
#    cannot let glass or leaves through, it has no block tag), so it is replaced by a mcfunction ray (aim/remote).
import json, os
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
def opt(t): return {"id": t, "required": False}

# ------------------------------------------------------------------ the tag (vanilla tags, plus convention tags when a mod loader has them)
SEE = ["#minecraft:replaceable", "#minecraft:flowers", "#minecraft:saplings", "#minecraft:leaves", "#minecraft:wool_carpets",
       "#minecraft:crops", "#minecraft:climbable", "#minecraft:fences", "#minecraft:fence_gates", "#minecraft:rails",
       "#minecraft:buttons", "#minecraft:pressure_plates", "#minecraft:banners", "#minecraft:candles", "#minecraft:cave_vines",
       "minecraft:glass", "minecraft:tinted_glass", "minecraft:glass_pane",
       "minecraft:white_stained_glass", "minecraft:orange_stained_glass", "minecraft:magenta_stained_glass",
       "minecraft:light_blue_stained_glass", "minecraft:yellow_stained_glass", "minecraft:lime_stained_glass",
       "minecraft:pink_stained_glass", "minecraft:gray_stained_glass", "minecraft:light_gray_stained_glass",
       "minecraft:cyan_stained_glass", "minecraft:purple_stained_glass", "minecraft:blue_stained_glass",
       "minecraft:brown_stained_glass", "minecraft:green_stained_glass", "minecraft:red_stained_glass", "minecraft:black_stained_glass",
       "minecraft:white_stained_glass_pane", "minecraft:orange_stained_glass_pane", "minecraft:magenta_stained_glass_pane",
       "minecraft:light_blue_stained_glass_pane", "minecraft:yellow_stained_glass_pane", "minecraft:lime_stained_glass_pane",
       "minecraft:pink_stained_glass_pane", "minecraft:gray_stained_glass_pane", "minecraft:light_gray_stained_glass_pane",
       "minecraft:cyan_stained_glass_pane", "minecraft:purple_stained_glass_pane", "minecraft:blue_stained_glass_pane",
       "minecraft:brown_stained_glass_pane", "minecraft:green_stained_glass_pane", "minecraft:red_stained_glass_pane",
       "minecraft:black_stained_glass_pane",
       "minecraft:iron_bars", "minecraft:chain", "minecraft:cobweb", "minecraft:light", "minecraft:snow", "minecraft:moss_carpet",
       "minecraft:pink_petals", "minecraft:torch", "minecraft:wall_torch", "minecraft:soul_torch", "minecraft:soul_wall_torch",
       "minecraft:redstone_torch", "minecraft:redstone_wall_torch", "minecraft:lantern", "minecraft:soul_lantern",
       "minecraft:end_rod", "minecraft:lightning_rod", "minecraft:redstone_wire", "minecraft:lever", "minecraft:tripwire",
       "minecraft:tripwire_hook", "minecraft:sugar_cane", "minecraft:sweet_berry_bush", "minecraft:brown_mushroom",
       "minecraft:red_mushroom", "minecraft:crimson_fungus", "minecraft:warped_fungus", "minecraft:lily_pad",
       "minecraft:small_dripleaf", "minecraft:spore_blossom", "minecraft:kelp", "minecraft:kelp_plant", "minecraft:sea_pickle",
       "minecraft:nether_wart", "minecraft:flower_pot", "minecraft:scaffolding", "minecraft:bamboo", "minecraft:bamboo_sapling",
       "minecraft:frogspawn", "minecraft:sculk_vein", "minecraft:glow_lichen", "minecraft:hanging_roots",
       "minecraft:pointed_dripstone", "minecraft:amethyst_cluster", "minecraft:small_amethyst_bud",
       "minecraft:medium_amethyst_bud", "minecraft:large_amethyst_bud",
       opt("#c:glass_blocks"), opt("#c:glass_panes"), opt("#c:fences"), opt("#c:fence_gates")]
jd(os.path.join(D, "tags", "block", "see_through.json"), {"values": SEE})
pp = os.path.join(D, "tags", "block", "packet_pass.json"); o = jl(pp)
if "#zy:see_through" not in o["values"]: o["values"].append("#zy:see_through")
jd(pp, o)

# ------------------------------------------------------------------ mcfunction rays
for f_ in ("link/step.mcfunction", "aim/step.mcfunction"):
    s = rd(f_)
    if "#zy:see_through" not in s:
        assert "execute unless block ~ ~ ~ #minecraft:replaceable run return 0" in s, f_
        wr(f_, s.replace("execute unless block ~ ~ ~ #minecraft:replaceable run return 0",
                         "execute unless block ~ ~ ~ #zy:see_through run return 0", 1))

# ------------------------------------------------------------------ Remote Contact: mcfunction ray instead of apoli:raycast
wr("aim/remote.mcfunction", "\n".join([
    "# as the ZyoN: Remote Contact (augment) — the first living being within 6 blocks of the aim, through see-through blocks",
    "tag @s add zy.rcs", "scoreboard players set #ray zy.tmp 0",
    "execute anchored eyes positioned ^ ^ ^0.4 run function zy:aim/remote_step",
    "tag @s remove zy.rcs"]) + "\n")
wr("aim/remote_step.mcfunction", "\n".join([
    "scoreboard players add #ray zy.tmp 1",
    "execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[dx=0,dy=0,dz=0,tag=!zy.rcs,type=!#zy:inert,sort=nearest,limit=1] if data entity @s Health unless entity @s[gamemode=spectator] run tag @s add zy.tgt",
    "execute if entity @e[tag=zy.tgt,limit=1] run return 1",
    "execute unless block ~ ~ ~ #zy:see_through run return 0",
    "execute if score #ray zy.tmp matches ..23 positioned ^ ^ ^0.25 run function zy:aim/remote_step"]) + "\n")
pl = os.path.join(P, "place.json"); pj = jl(pl); n = [0]
def fix(x):
    if isinstance(x, dict):
        if x.get("type") == "apoli:raycast" and x.get("distance") == 6:
            n[0] += 1
            return {"type": "apoli:execute_command", "command": "function zy:aim/remote"}
        return {k: fix(v) for k, v in x.items()}
    if isinstance(x, list): return [fix(v) for v in x]
    return x
pj = fix(pj); jd(pl, pj)
print("aim applied: see_through", len(SEE), "entries, remote raycast replaced:", n[0])

# ------------------------------------------------------------------ charged hand: right-click a see-through block = touch what is behind it
# Touching a being is vanilla's entity use (client-side pick): the client cannot pick a mob behind tall grass or glass.
# When the charged hand right-clicks a block of #zy:see_through instead, a ray (3.5 blocks, the touch reach) finds the
# being behind it and runs exactly the actor actions of zy:touch (seal/touch, ring mount, sparks).
wr("aim/touch.mcfunction", "\n".join([
    "# as a ZyoN with a charged hand that right-clicked a see-through block: the first living being behind it, 3.5 blocks",
    "tag @e[tag=zy.tgt] remove zy.tgt", "scoreboard players set @s zy.rtg 0",
    "tag @s add zy.rcs", "scoreboard players set #ray zy.tmp 0",
    "execute anchored eyes positioned ^ ^ ^0.4 run function zy:aim/touch_step",
    "tag @s remove zy.rcs",
    "execute if entity @e[tag=zy.tgt,limit=1] run scoreboard players set @s zy.rtg 1"]) + "\n")
wr("aim/touch_step.mcfunction", "\n".join([
    "scoreboard players add #ray zy.tmp 1",
    "execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[dx=0,dy=0,dz=0,tag=!zy.rcs,type=!#zy:inert,sort=nearest,limit=1] if data entity @s Health unless entity @s[gamemode=spectator] run tag @s add zy.tgt",
    "execute if entity @e[tag=zy.tgt,limit=1] run return 1",
    "execute unless block ~ ~ ~ #zy:see_through run return 0",
    "execute if score #ray zy.tmp matches ..13 positioned ^ ^ ^0.25 run function zy:aim/touch_step"]) + "\n")
tj = jl(os.path.join(P, "touch.json"))
actor = [a for a in tj["bientity_action"]["actions"] if a.get("type") == "apoli:actor_action"][0]["action"]
jd(os.path.join(P, "touch_through.json"), {
    "type": "apoli:action_on_block_use", "hidden": True, "condition": tj["condition"], "hands": ["main_hand"],
    "block_condition": {"type": "apoli:in_tag", "tag": "zy:see_through"}, "action_result": "success",
    "entity_action": {"type": "apoli:and", "actions": [
        {"type": "apoli:execute_command", "command": "function zy:aim/touch"},
        {"type": "apoli:if_else", "condition": {"type": "apoli:scoreboard", "objective": "zy.rtg", "comparison": "==", "compare_to": 1},
         "if_action": actor},
        {"type": "apoli:execute_command", "command": "tag @e[tag=zy.tgt] remove zy.tgt"}]}})
op = os.path.join(D, "origins", "zyon.json"); o = jl(op)
if "zy:touch_through" not in o["powers"]: o["powers"].append("zy:touch_through")
jd(op, o)
LD = "scoreboard objectives add zy.rtg dummy"
s = rd("load.mcfunction")
if LD not in s: wr("load.mcfunction", s.rstrip("\n") + "\n" + LD + "\n")
print("charged hand through see-through blocks: zy:touch_through")
