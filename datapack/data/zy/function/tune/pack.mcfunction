#> zy:tune/pack
#
# Range tout l'état du régleur dans un seul entier pour le HUD.
#
# Appelée par : zy:tune/push
# Scores :
#   zy.tmode   1 quand le ZyoN tient l'Émetteur en main principale (mode régleur).
#   zy.tsel    ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).
#   zy.lct     type du sceau affiché par le régleur (même numérotation que zy.sel).
#   zy.tin     valeur d'entrée affichée par le régleur.
#   zy.tout    valeur de sortie affichée par le régleur.

function zy:tune/bits
scoreboard players operation #tq zy.tmp = @s zy.tmode
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players operation #tq zy.tmp += @s zy.tsel
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players operation #tq zy.tmp += @s zy.lct
scoreboard players operation #tq zy.tmp *= #100 zy.tmp
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players set #tl zy.tmp 5
execute if score #b1 zy.tmp matches 1 run scoreboard players operation #tl zy.tmp = @s zy.tin
scoreboard players set #tr zy.tmp 5
execute if score #b2 zy.tmp matches 1 run scoreboard players operation #tr zy.tmp = @s zy.tout
scoreboard players operation #tq zy.tmp += #tl zy.tmp
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players operation #tq zy.tmp += #tr zy.tmp
