#> zy:type/alteration/burst
#
# Rupture de l'Altération : nuage toxique sur les hostiles proches, et partage des effets au palier 7.
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/release
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr4     Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.

execute if score @a[tag=zy.cur,limit=1] zy.tier matches 7.. if score @a[tag=zy.cur,limit=1] zy.pr4 matches 1 run function zy:type/alteration/release
execute as @e[distance=..4,type=!#zy:inert,type=!player,tag=!zy.m] run function zy:util/foe
execute as @e[distance=..4,type=!#zy:inert,type=!player,tag=!zy.m,tag=zy.foe] at @s run effect give @s minecraft:poison 5 0 true
execute as @e[distance=..4,type=!#zy:inert,type=!player,tag=!zy.m,tag=zy.foe] at @s run effect give @s minecraft:weakness 5 0 true
execute if score @s zy.ten matches 2 as @e[distance=..4,type=!#zy:inert,type=!player,tag=!zy.m,tag=zy.foe] run effect give @s minecraft:wither 4 1 true
function zy:fx/scan/alteration
particle minecraft:dust{color:[0.38,0.86,0.38],scale:1.8} ~ ~1 ~ 2 0.5 2 0 60 normal
particle minecraft:witch ~ ~1 ~ 1.5 0.4 1.5 0.1 40 normal
playsound minecraft:entity.splash_potion.break player @a ~ ~ ~ 1 0.8
