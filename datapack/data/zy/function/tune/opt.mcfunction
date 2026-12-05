# option of the seal in sight, forward (wheel up) or back (wheel down)
execute if score @s zy.lct matches 3 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t3
execute if score @s zy.lct matches 5 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t5
execute if score @s zy.lct matches 6 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t6
execute if score @s zy.lct matches 8 as @e[tag=zy.lsel,limit=1] at @s run return run function zy:link/bopt/t8
execute if score #dir zy.tmp matches 1 run return run function zy:link/opt
execute if score @s zy.lct matches 1 run return run function zy:link/optb/p3
execute if score @s zy.lct matches 2 run return run function zy:link/optb/p12
execute if score @s zy.lct matches 4 run return run function zy:link/optb/p6
execute if score @s zy.lct matches 7 run return run function zy:link/optb/p15
