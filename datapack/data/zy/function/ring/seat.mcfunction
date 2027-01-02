#> zy:ring/seat
#
# Ajuste la hauteur de l'anneau aux pieds du porteur qu'il chevauche (décalage en centièmes).
#
# Appelée par : zy:ring/follow
# Scores :
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).
#   zy.off     sur un anneau : décalage vertical déjà appliqué, pour ne le recalculer que s'il change.

execute on vehicle at @s summon minecraft:marker run function zy:util/pos
execute store result score #vy zy.tmp run data get storage zy:m pos[1] 100
execute store result score #ry zy.tmp run data get entity @s Pos[1] 100
scoreboard players operation #vy zy.tmp -= #ry zy.tmp
scoreboard players add #vy zy.tmp 4
scoreboard players operation #vy zy.tmp += @s zy.layer
execute unless score #vy zy.tmp = @s zy.off run function zy:ring/offset
