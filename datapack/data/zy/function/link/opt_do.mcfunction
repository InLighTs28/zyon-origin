execute if score @s zy.lcard matches 2 run return run function zy:link/opt/p16
execute unless score @s zy.lcard matches 1 run return 0
execute if score @s zy.lct matches 1 run return run function zy:link/opt/p3
execute if score @s zy.lct matches 2 run return run function zy:link/opt/p12
execute if score @s zy.lct matches 4 run return run function zy:link/opt/p6
execute if score @s zy.lct matches 7 run return run function zy:link/opt/p15
execute if score @s zy.lct matches 3 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t3
execute if score @s zy.lct matches 5 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t5
execute if score @s zy.lct matches 6 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t6
execute if score @s zy.lct matches 8 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t8
playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6
