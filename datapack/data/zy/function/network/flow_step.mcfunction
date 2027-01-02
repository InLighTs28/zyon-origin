#> zy:network/flow_step
#
# Un pas des impulsions le long du lien (récursif).
#
# Appelée par : zy:network/flow_link

scoreboard players add #s zy.tmp 1
scoreboard players remove #b zy.tmp 1
scoreboard players operation #m zy.tmp = #s zy.tmp
execute if score #dir zy.tmp matches 1 run scoreboard players operation #m zy.tmp -= #ph zy.tmp
execute unless score #dir zy.tmp matches 1 run scoreboard players operation #m zy.tmp += #ph zy.tmp
scoreboard players operation #m zy.tmp %= #k8 zy.tmp
execute if score #m zy.tmp matches 0 unless score #fl zy.tmp matches 1 run function zy:network/flow_p with storage zy:m f
execute if score #dir zy.tmp matches 2 run scoreboard players operation #m zy.tmp = #s zy.tmp
execute if score #dir zy.tmp matches 2 run scoreboard players operation #m zy.tmp -= #ph zy.tmp
execute if score #dir zy.tmp matches 2 run scoreboard players operation #m zy.tmp %= #k8 zy.tmp
execute if score #dir zy.tmp matches 2 if score #m zy.tmp matches 4 unless score #fl zy.tmp matches 1 run function zy:network/flow_p with storage zy:m f
execute if score #hot zy.tmp matches 1 if score #m zy.tmp matches 2 run particle minecraft:electric_spark ~ ~ ~ 0.05 0.05 0.05 0.03 1 force @a[tag=zy.cur,limit=1]
$execute if score #b zy.tmp matches 1.. unless entity @e[tag=zy.up,distance=..$(e)] positioned ^ ^ ^$(st) run function zy:network/flow_step with storage zy:m ls
