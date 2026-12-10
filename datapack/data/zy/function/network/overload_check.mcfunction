#> zy:network/overload_check
#
# Un être porte 4 sceaux ou plus : lance la surcharge (si elle est autorisée).
#
# Exécutée en tant que l'être scellé.
#
# Appelée par : zy:core/second
# Scores :
#   zy.stack   sur une entité : nombre de sceaux qu'elle porte (4 au plus).
#   zy.over    1 quand le ZyoN est en surcharge (plus de sceaux que son plafond).

function zy:seal/stack
execute if score @s zy.stack matches 4.. unless score @s zy.over matches 1.. run function zy:network/overload_start
execute if score @s zy.stack matches ..3 run scoreboard players set @s zy.over 0
