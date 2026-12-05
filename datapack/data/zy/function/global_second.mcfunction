scoreboard players set #t zy.t 0
execute as @e[scores={zy.given=1..}] unless entity @s[tag=zy.s0,scores={zy.i0=1..}] run scoreboard players remove @s zy.given 1
execute as @e[tag=zy.m] run function zy:seal/check_owner
tag @e[tag=zy.lit,predicate=!zy:on_fire] remove zy.lit
execute as @e[type=item_display,tag=zy.ring] if items entity @s contents minecraft:leather_horse_armor run function zy:ring/migrate
execute as @e[type=item_display,tag=zy.ring] run function zy:ring/spin
scoreboard players enable @a[tag=zy.z] zy.cfg
execute as @a[tag=zy.debug] run function zy:debug/sidebar_tick
scoreboard players enable @a zy.ok
