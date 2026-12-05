# as the ZyoN, once per second: every bearer with IN > 0 shares the effects it really carries (any effect, modded too)
# with every bearer whose OUT > 0. Copy = same amplifier, remaining time x IN/4 x OUT/4 (max 60 s), visible particles.
# The source keeps its own effect. Effects given by other seals (hidden particles) are not shared.
scoreboard players set #rel zy.tmp 0
scoreboard players operation #amode zy.tmp = @s zy.p6
execute if score @s zy.tier matches ..4 if score #amode zy.tmp matches 1 run return 0
tag @e[tag=zy.mine,tag=zy.s4,tag=!zy.resist,scores={zy.o4=1..}] add zy.arx
execute as @e[tag=zy.mine,tag=zy.s4,scores={zy.i4=1..}] run function zy:type/alteration/source
tag @e[tag=zy.arx] remove zy.arx
execute unless score @s zy.p6 matches 1 if score @s zy.tier matches 5.. if entity @e[tag=zy.mine,tag=zy.s4,tag=!zy.lit,predicate=zy:on_fire,scores={zy.i4=1..}] as @e[tag=zy.mine,tag=zy.s4,type=!player,predicate=!zy:on_fire,scores={zy.o4=1..}] run function zy:type/alteration/ignite
