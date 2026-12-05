# HUD resource zy:hud/tune_v = mode*1e6 + gauge*1e5 + type*1e4 + IN*10 + OUT (5 = no such channel); sent on change
scoreboard players set #tq zy.tmp 0
execute if score @s zy.lcard matches 1.. run function zy:tune/pack
execute unless score @s zy.qtune = #tq zy.tmp run apoli:resource operation @s zy:hud/tune_v = #tq zy.tmp
scoreboard players operation @s zy.qtune = #tq zy.tmp
