#> zy:type/life/read
#
# Lit les PV du porteur (une seule lecture par tick) : zy.dmg = PV précédents − PV actuels, puis zy.hp = PV
# actuels.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:type/life/tick
# Scores :
#   zy.dmg     sur un porteur de Vie : PV perdus depuis la seconde précédente.
#   zy.hp      sur un porteur de Vie : ses PV relevés à la seconde précédente.

execute store result score #h zy.tmp run data get entity @s Health 10
scoreboard players operation @s zy.dmg = @s zy.hp
scoreboard players operation @s zy.dmg -= #h zy.tmp
scoreboard players operation @s zy.hp = #h zy.tmp
