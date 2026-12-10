#> zy:type/life/spread
#
# Le porteur vient d'être blessé : il envoie (débit × ENTRÉE) de la blessure, partagée entre les porteurs qui
# reçoivent (SORTIE > 0), et récupère ce qui a vraiment été livré. Redistribution pure : le réseau n'ajoute
# aucun dégât.
#
# Exécutée en tant que et à la position du porteur blessé (tag zy.src).
#
# Appelée par : zy:type/life/tick
# Scores :
#   zy.dmg     sur un porteur de Vie : PV perdus depuis la seconde précédente.
#   zy.i1      Vie : débit d'entrée (0 à 4).
#   zy.o1      Vie : débit de sortie (0 à 4).

# en tant que porteur de Vie qui vient de perdre des PV : il envoie (débit x ENTRÉE) de la blessure, répartie entre les porteurs qui reçoivent (SORTIE > 0),
# et récupère ce qui a vraiment été livré. Simple redistribution : le réseau n'ajoute aucun dégât.
tag @s add zy.src
scoreboard players operation #d zy.tmp = @s zy.dmg
scoreboard players operation #d zy.tmp *= #rate zy.tmp
scoreboard players operation #d zy.tmp /= #100 zy.tmp
scoreboard players operation #d zy.tmp *= @s zy.i1
scoreboard players operation #d zy.tmp /= #k4 zy.tmp
execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s1,tag=!zy.src,tag=!zy.iso,scores={zy.o1=1..}]
execute if score #n zy.tmp matches 2.. run scoreboard players operation #d zy.tmp /= #n zy.tmp
scoreboard players set #tot zy.tmp 0
execute if score #d zy.tmp matches 1.. if score #n zy.tmp matches 1.. as @e[tag=zy.mine,tag=zy.s1,tag=!zy.src,tag=!zy.iso,scores={zy.o1=1..}] at @s run function zy:type/life/receive
execute if score #tot zy.tmp matches 1.. run function zy:type/life/heal_mark
execute if score #tot zy.tmp matches 1.. if entity @s[type=!#zy:hostile,tag=!zy.cur] run function zy:prog/heal
tag @s remove zy.src
