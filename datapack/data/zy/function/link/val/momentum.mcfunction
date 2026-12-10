#> zy:link/val/momentum
#
# Valeur en direct affichée sous l'anneau pour un porteur de momentum (#v1, #v2), avec la même formule que
# l'effet réel pour que l'affichage ne mente pas.
#
# Appelée par : zy:link/read
# Scores :
#   zy.mg      sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN.

# % de sa vitesse que ce porteur te donne vraiment
execute store result score #x zy.tmp run attribute @s minecraft:generic.movement_speed get 10000
scoreboard players operation #x zy.tmp += @s zy.mg
scoreboard players operation #v1 zy.tmp = @s zy.mg
scoreboard players operation #v1 zy.tmp *= #100 zy.tmp
execute if score #x zy.tmp matches 1.. run scoreboard players operation #v1 zy.tmp /= #x zy.tmp
execute if score #x zy.tmp matches ..0 run scoreboard players set #v1 zy.tmp 0
