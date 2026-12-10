#> zy:link/opt_do
#
# Aiguillage de l'option selon le type de sceau affiché (zy.lct) : options du réseau entier (p3, p6, p12, p15,
# p16) ou option propre au porteur (bopt/t3, t5, t6, t8).
#
# Appelée par : zy:link/opt
# Scores :
#   zy.lcard   carte affichée par le régleur (1 sceau, 2 options du réseau…).
#   zy.lct     type du sceau affiché par le régleur (même numérotation que zy.sel).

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
