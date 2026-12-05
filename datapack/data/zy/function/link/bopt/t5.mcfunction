# Perception mode of this bearer: erase -> reveal
execute if entity @s[tag=zy.ghosted] run function zy:type/perception/clean
tag @s remove zy.s5
tag @s remove zy.fxp5
scoreboard players set #type zy.tmp 5
function zy:ring/remove_type
tag @s add zy.s8
tag @s add zy.fxp8
function zy:seal/stack
scoreboard players set #type zy.tmp 8
function zy:ring/add
particle minecraft:electric_spark ~ ~1 ~ 0.3 0.5 0.3 0.1 10 force
playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.6 1.5
