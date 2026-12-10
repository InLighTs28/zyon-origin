#> zy:tune/up
#
# Molette vers le haut (accroupi) : augmente la jauge sélectionnée d'un cran (25 %).
#
# Appelée par : pouvoir input/tune_up
# Scores :
#   zy.tmode   1 quand le ZyoN tient l'Émetteur en main principale (mode régleur).
#   zy.lct     type du sceau affiché par le régleur (même numérotation que zy.sel).
#   zy.lcard   carte affichée par le régleur (1 sceau, 2 options du réseau…).
#   zy.tsel    ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).

# molette vers le haut avec l'Émetteur en main principale
scoreboard players set #dir zy.tmp 1
execute unless score @s zy.tmode matches 1 run return 0
tag @s add zy.cur
scoreboard players operation #lt zy.tmp = @s zy.lct
execute if score @s zy.lcard matches 1 as @e[tag=zy.lsel,limit=1] run function zy:link/ld
execute if score @s zy.lcard matches 2 run function zy:link/opt/p16
execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 3 run function zy:tune/opt
execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 1 as @e[tag=zy.lsel,limit=1] at @s run function zy:tune/in
execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 2 as @e[tag=zy.lsel,limit=1] at @s run function zy:tune/out
execute if score @s zy.lcard matches 1 if score @s zy.tsel matches 1..2 as @e[tag=zy.lsel,limit=1] run function zy:link/sv
execute if score @s zy.lcard matches 1 run function zy:link/aim
tag @s remove zy.cur
function zy:tune/push
