#> zy:type/perception/clean
#
# Fin de l'effacement : retire le pouvoir et l'ancienne équipe zy.ghost.
#
# Appelée par : zy:core/second, zy:link/bopt/t5, zy:link/bopt/t8, zy:seal/clear

power revoke @s zy:erased
execute if entity @s[team=zy.ghost] run team leave @s
effect clear @s minecraft:invisibility
tag @s remove zy.ghosted
