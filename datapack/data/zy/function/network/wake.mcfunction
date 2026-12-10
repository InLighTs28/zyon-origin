#> zy:network/wake
#
# Le porteur revient à portée : son sceau se réveille et reprend ses PV de référence.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:network/links
# Scores :
#   zy.dorm    sur un sceau : ticks restants avant le sommeil quand il est trop loin de son ZyoN.
#   zy.hp      sur un porteur de Vie : ses PV relevés à la seconde précédente.

tag @s remove zy.dormant
tag @s add zy.mine
scoreboard players set @s zy.dorm 0
execute store result score @s zy.hp run data get entity @s Health 10
scoreboard players set #mode zy.tmp 0
function zy:ring/recolor
playsound zy:net.confirm player @a ~ ~ ~ 0.8 2
particle minecraft:electric_spark ~ ~0.3 ~ 0.5 0.1 0.5 0.3 20 normal
function zy:msg/link_restored
