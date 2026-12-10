#> zy:type/essence/give
#
# Un porteur reçoit de ta réserve (mode soutien).
#
# Exécutée en tant que le porteur qui reçoit.
#
# Appelée par : zy:type/essence/support
# Scores :
#   zy.xs      sur un porteur de Transfusion : son modificateur, en centièmes (négatif = il perd).
#   zy.i6      Transfusion : débit d'entrée (0 à 4).
#   zy.eff     sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
#   zy.xg      sur un porteur de Transfusion : gain en cours à reverser au ZyoN.

# en tant que porteur qui reçoit (mode soutien) : il prend jusqu'à son plafond x ENTRÉE/4 x efficacité dans ta réserve
scoreboard players set #x zy.tmp 0
execute if score @s zy.xs matches 0 run scoreboard players set #x zy.tmp 600
execute if score @s zy.xs matches 1 run scoreboard players set #x zy.tmp 200
execute if score @s zy.xs matches 2 run scoreboard players set #x zy.tmp 600
scoreboard players operation #x zy.tmp *= @s zy.i6
scoreboard players operation #x zy.tmp /= #k4 zy.tmp
scoreboard players operation #x zy.tmp *= @s zy.eff
scoreboard players operation #x zy.tmp /= #100 zy.tmp
execute if score @s zy.xs matches 0 if score #x zy.tmp > #pa zy.tmp run scoreboard players operation #x zy.tmp = #pa zy.tmp
execute if score @s zy.xs matches 0 run scoreboard players operation #pa zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 0 run scoreboard players operation #ta zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 1 if score #x zy.tmp > #pt zy.tmp run scoreboard players operation #x zy.tmp = #pt zy.tmp
execute if score @s zy.xs matches 1 run scoreboard players operation #pt zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 1 run scoreboard players operation #tt zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 2 if score #x zy.tmp > #ph zy.tmp run scoreboard players operation #x zy.tmp = #ph zy.tmp
execute if score @s zy.xs matches 2 run scoreboard players operation #ph zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 2 run scoreboard players operation #th zy.tmp -= #x zy.tmp
scoreboard players operation #new zy.tmp = #x zy.tmp
execute unless score #new zy.tmp = @s zy.xg run function zy:type/essence/bset
execute if score #x zy.tmp matches 1.. run particle minecraft:wax_on ~ ~1 ~ 0.3 0.4 0.3 0.3 2 force
