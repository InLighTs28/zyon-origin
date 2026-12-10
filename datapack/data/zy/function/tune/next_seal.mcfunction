#> zy:tune/next_seal
#
# Le porteur a plusieurs sceaux : passe au suivant, sur sa première jauge.
#
# Appelée par : zy:tune/click
# Scores :
#   zy.lpk     lequel des sceaux du porteur visé est affiché.
#   zy.tsel    ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).

# le porteur visé porte plusieurs sceaux : afficher le suivant, sur sa première jauge
scoreboard players add @s zy.lpk 1
scoreboard players set @s zy.tsel 1
playsound zy:ui.tick player @s ~ ~ ~ 0.7 0.9
playsound zy:ui.blip player @s ~ ~ ~ 0.4 1.6
execute if entity @s[tag=zy.cur] run return run function zy:link/aim
tag @s add zy.cur
function zy:link/aim
tag @s remove zy.cur
