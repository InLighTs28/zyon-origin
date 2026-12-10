#> zy:type/momentum/tag_pull
#
# Joueur porteur : tag d'attraction zy.mp1 … mp4 selon la force (SORTIE).
#
# Appelée par : zy:type/momentum/pull
# Scores :
#   zy.o3      Élan : débit de sortie (0 à 4).

execute if score @s zy.o3 matches 1 run tag @s add zy.mp1
execute if score @s zy.o3 matches 2 run tag @s add zy.mp2
execute if score @s zy.o3 matches 3 run tag @s add zy.mp3
execute if score @s zy.o3 matches 4 run tag @s add zy.mp4
