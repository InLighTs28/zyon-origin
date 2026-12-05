# Momentum mode of this bearer: 0 pull, 1 push, 2 leash
scoreboard players operation @s zy.mm += #dir zy.tmp
execute if score @s zy.mm matches 3.. run scoreboard players set @s zy.mm 0
execute if score @s zy.mm matches ..-1 run scoreboard players set @s zy.mm 2
particle minecraft:cloud ~ ~0.3 ~ 0.3 0.1 0.3 0.02 8 force
playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.6 1.5
