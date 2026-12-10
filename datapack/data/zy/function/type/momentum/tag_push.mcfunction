#> zy:type/momentum/tag_push
#
# Joueur porteur : tag de répulsion zy.mq1 … mq4 selon la force.
#
# Appelée par : zy:type/momentum/pull
# Scores :
#   zy.o3      Élan : débit de sortie (0 à 4).

execute if score @s zy.o3 matches 1 run tag @s add zy.mq1
execute if score @s zy.o3 matches 2 run tag @s add zy.mq2
execute if score @s zy.o3 matches 3 run tag @s add zy.mq3
execute if score @s zy.o3 matches 4 run tag @s add zy.mq4
