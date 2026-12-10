#> zy:type/life/receive
#
# Un porteur reçoit sa part de la blessure, selon son efficacité et sa SORTIE.
#
# Exécutée en tant que le porteur qui reçoit.
#
# Appelée par : zy:type/life/spread
# Scores :
#   zy.eff     sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
#   zy.o1      Vie : débit de sortie (0 à 4).
#   zy.acc     accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.
#   zy.hp      sur un porteur de Vie : ses PV relevés à la seconde précédente.

scoreboard players operation #a zy.tmp = #d zy.tmp
scoreboard players operation #a zy.tmp *= @s zy.eff
scoreboard players operation #a zy.tmp /= #100 zy.tmp
scoreboard players operation #a zy.tmp *= @s zy.o1
scoreboard players operation #a zy.tmp /= #k4 zy.tmp
execute if entity @s[type=player] run function zy:type/life/safeguard
execute if score #a zy.tmp matches ..0 run return 0
scoreboard players operation @s zy.acc += #a zy.tmp
scoreboard players operation #tot zy.tmp += #a zy.tmp
scoreboard players operation #v zy.tmp = #a zy.tmp
scoreboard players operation #v zy.tmp *= #10 zy.tmp
function zy:util/dec
function zy:type/life/hit with storage zy:m dec
particle dust{color:[0.94,0.25,0.28],scale:1.0} ~ ~1 ~ 0.3 0.5 0.3 0 12 normal
particle minecraft:electric_spark ~ ~1 ~ 0.2 0.4 0.2 0.1 4
execute store result score @s zy.hp run data get entity @s Health 10
