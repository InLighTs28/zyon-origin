#> zy:type/alteration/pick
#
# Décide si cet effet est partagé selon sa catégorie (1 néfaste, 2 bénéfique, 3 jamais, 0 inconnu = effet
# moddé, partagé seulement en mode TOUS) et l'option du réseau.
#
# Appelée par : zy:type/alteration/each
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr4     Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.

# catégorie : 1 néfaste, 2 bénéfique (palier 5+), 3 jamais, 0 inconnu (moddé : partagé en mode TOUS seulement)
data modify storage zy:alt a set value {id:"",sec:0,amp:0}
data modify storage zy:alt a.id set from storage zy:alt e.id
scoreboard players set #cat zy.tmp 0
function zy:type/alteration/cat with storage zy:alt a
scoreboard players set #ok zy.tmp 0
execute if score #cat zy.tmp matches 1 unless score #amode zy.tmp matches 1 run scoreboard players set #ok zy.tmp 1
execute if score #cat zy.tmp matches 2 unless score #amode zy.tmp matches 0 if score @a[tag=zy.cur,limit=1] zy.tier matches 5.. if score @a[tag=zy.cur,limit=1] zy.pr4 matches 1 run scoreboard players set #ok zy.tmp 1
execute if score #cat zy.tmp matches 0 if score #amode zy.tmp matches 2 run scoreboard players set #ok zy.tmp 1
execute if score #ok zy.tmp matches 0 run return 0
execute store result storage zy:alt a.amp int 1 run data get storage zy:alt e.amplifier
execute store result score #dt zy.tmp run data get storage zy:alt e.duration
execute if score #dt zy.tmp matches ..-1 run scoreboard players set #dt zy.tmp 200
execute if score #dt zy.tmp matches 1201.. run scoreboard players set #dt zy.tmp 1200
scoreboard players operation #dt zy.tmp *= #ain zy.tmp
execute as @e[tag=zy.arx,tag=!zy.asrc] run function zy:type/alteration/give
