# every tick from core/tick: while V is held (console open), find the own bearer in sight
tag @e[tag=zy.lsel] remove zy.lsel
scoreboard players set @s zy.lcard 0
execute unless score @s zy.con matches 1 run return 0
scoreboard players set #ray zy.tmp 0
execute anchored eyes positioned ^ ^ ^0.6 run function zy:link/step
execute unless entity @e[tag=zy.lsel,limit=1] run return 0
scoreboard players set @s zy.lcard 1
execute as @e[tag=zy.lsel,limit=1] run function zy:link/read
scoreboard players operation @s zy.lct = #lt zy.tmp
scoreboard players operation @s zy.lci = #li zy.tmp
scoreboard players operation @s zy.lco = #lo zy.tmp
execute if score #g4 zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,1.0,1.0],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 6 force @s
