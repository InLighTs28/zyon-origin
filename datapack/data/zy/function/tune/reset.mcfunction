execute as @e[tag=zy.lsel,limit=1] run scoreboard players set @s zy.lin 4
execute as @e[tag=zy.lsel,limit=1] run scoreboard players set @s zy.lout 4
execute at @e[tag=zy.lsel,limit=1] run particle minecraft:electric_spark ~ ~0.8 ~ 0.4 0.5 0.4 0.15 18 force
playsound zy:console.open player @s ~ ~ ~ 0.6 1.5
execute as @e[tag=zy.lsel,limit=1] run function zy:link/sv
scoreboard players set @s zy.tin 4
scoreboard players set @s zy.tout 4
function zy:tune/push
