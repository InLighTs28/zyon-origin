#> zy:prog/pearl_start
#
# Perle lancée : retient la position de départ.
#
# Appelée par : zy:prog/detect
# Scores :
#   zy.pearl   perles de l'Ender lancées (critère minecraft.used).
#   zy.ept     perle lancée : secondes avant de vérifier la distance parcourue.
#   zy.epx     perle lancée : X de départ.
#   zy.epz     perle lancée : Z de départ.

scoreboard players set @s zy.pearl 0
scoreboard players set @s zy.ept 5
execute at @s summon minecraft:marker run function zy:util/pos
execute store result score @s zy.epx run data get storage zy:m pos[0]
execute store result score @s zy.epz run data get storage zy:m pos[2]
