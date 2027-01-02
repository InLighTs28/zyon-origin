#> zy:multi/react/tp
#
# Joueur scellé, chaque tick : un saut de 12 blocs ou plus en un tick = téléportation (perle ou pouvoir
# d'origine). Compare la position avec celle du tick précédent. La position est lue une seule fois (copie dans
# le stockage zy:m tp) au lieu de trois lectures NBT du joueur.
#
# Appelée par : zy:tick
# Scores :
#   zy.tpk     réaction Ancre : 1 quand la position de l'entité est mémorisée.
#   zy.tpx     réaction Ancre : X mémorisé.
#   zy.tpy     réaction Ancre : Y mémorisé.
#   zy.tpz     réaction Ancre : Z mémorisé.

# en tant que joueur scellé, chaque tick : un saut de 12 blocs ou plus en un tick = téléportation (toute origine, perles comprises)
execute at @s summon minecraft:marker run function zy:util/pos
execute store result score #x zy.tmp run data get storage zy:m pos[0]
execute store result score #y zy.tmp run data get storage zy:m pos[1]
execute store result score #z zy.tmp run data get storage zy:m pos[2]
execute if score @s zy.tpk matches 1 run function zy:multi/react/tp_cmp
scoreboard players operation @s zy.tpx = #x zy.tmp
scoreboard players operation @s zy.tpy = #y zy.tmp
scoreboard players operation @s zy.tpz = #z zy.tmp
scoreboard players set @s zy.tpk 1
