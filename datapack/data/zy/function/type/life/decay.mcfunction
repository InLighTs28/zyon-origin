#> zy:type/life/decay
#
# Les dégâts accumulés (zy.acc) baissent de 20 % par seconde.
#
# Appelée par : zy:core/second
# Scores :
#   zy.acc     accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.

scoreboard players set #k zy.tmp 8
scoreboard players operation @s zy.acc *= #k zy.tmp
scoreboard players operation @s zy.acc /= #10 zy.tmp
