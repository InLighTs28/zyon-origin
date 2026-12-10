#> zy:type/anchor/swap
#
# Échange de deux positions : un marqueur retient la première, on téléporte A sur B, puis B sur le marqueur.
# Méthode classique pour échanger deux entités.
#
# Appelée par : zy:type/anchor/release, zy:type/anchor/self
# Scores :
#   zy.tpk     réaction Ancre : 1 quand la position de l'entité est mémorisée.

summon minecraft:marker ~ ~ ~ {Tags:["zy.anchor"]}
execute at @e[tag=zy.ancB,limit=1] run tp @s ~ ~ ~
tp @e[tag=zy.ancB,limit=1] @e[type=marker,tag=zy.anchor,limit=1]
kill @e[type=marker,tag=zy.anchor]
scoreboard players reset @s zy.tpk
scoreboard players reset @e[tag=zy.ancB] zy.tpk
