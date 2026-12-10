#> zy:ring/setup
#
# Initialise l'anneau tout juste invoqué : identifiant du porteur (zy.uid), couche, type, taille, puis le fait
# chevaucher son porteur.
#
# Exécutée en tant que le nouvel anneau.
#
# Appelée par : zy:ring/add
# Scores : zy.uid, zy.layer, zy.stype, zy.rs, zy.spin, zy.age, zy.off, zy.owner (définitions dans
# docs/GLOSSAIRE.md)

scoreboard players operation @s zy.uid = #uidv zy.tmp
scoreboard players operation @s zy.layer = #lay zy.tmp
scoreboard players operation @s zy.stype = #type zy.tmp
scoreboard players operation @s zy.rs = #rsv zy.tmp
scoreboard players set @s zy.spin 0
scoreboard players set @s zy.age 2
scoreboard players set @s zy.off 0
scoreboard players operation @s zy.owner = #o zy.tmp
function zy:ring/text with storage zy:m ring
execute unless entity @e[tag=zy.ringhost,type=player] run ride @s mount @e[tag=zy.ringhost,limit=1]
execute if entity @e[tag=zy.ringhost,type=player] run function zy:ring/queue_mount
tag @s remove zy.ringnew
