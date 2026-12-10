#> zy:core/count
#
# Compte les sceaux du ZyoN, par type (zy.n0 … zy.n8 via count_detail) et au total (zy.count), pour le HUD, le
# coût d'entretien et les limites.
#
# Appelée par : zy:core/pulse, zy:core/second, zy:debug/info, zy:debug/seal_dummies, zy:seal/dissolve_all, zy:seal/place, et 1 autres
# Scores :
#   zy.count   nombre de sceaux actifs posés par ce ZyoN.
#   zy.siphons nombre de sources de Siphon actives.

scoreboard players set @s zy.count 0
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s1]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s2]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s3]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s4]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s5]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s6]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s7]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.owned,tag=zy.s8]
scoreboard players operation @s zy.count += #c zy.tmp
execute store result score @s zy.siphons if entity @e[tag=zy.owned,tag=zy.s0]
function zy:core/count_detail
