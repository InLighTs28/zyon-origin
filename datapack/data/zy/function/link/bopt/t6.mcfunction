# Transfusion stat of this bearer: 0 armor, 1 attack, 2 max health (tier 6)
scoreboard players operation @s zy.xs += #dir zy.tmp
execute if score @s zy.xs matches 2 if score @a[tag=zy.cur,limit=1] zy.tier matches ..5 if score #dir zy.tmp matches 1 run scoreboard players set @s zy.xs 0
execute if score @s zy.xs matches 3.. run scoreboard players set @s zy.xs 0
execute if score @s zy.xs matches ..-1 if score @a[tag=zy.cur,limit=1] zy.tier matches ..5 run scoreboard players set @s zy.xs 1
execute if score @s zy.xs matches ..-1 run scoreboard players set @s zy.xs 2
scoreboard players set #new zy.tmp 0
function zy:type/essence/bset
particle minecraft:wax_on ~ ~1 ~ 0.3 0.5 0.3 0.5 10 force
playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.6 1.5
