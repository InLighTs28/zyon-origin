#> zy:network/cables
#
# Dessine les câbles visibles du réseau (une fois par seconde).
#
# Appelée par : zy:core/second

execute as @e[tag=zy.owned,tag=!zy.dormant,tag=!zy.cur] at @s run function zy:network/cable
