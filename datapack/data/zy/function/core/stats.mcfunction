#> zy:core/stats
#
# Recalcule le palier à partir de la Résonance, puis toutes les valeurs qui en dépendent : nombre de sceaux
# (zy.cap), portée (zy.range), débit, multiplicateurs. Les augmentations (zy.a*) ajustent ensuite.
#
# Appelée par : zy:core/begin, zy:core/cycle_next, zy:core/cycle_prev, zy:core/death, zy:core/sever, zy:debug/reset, et 14 autres
# Scores : zy.tier, zy.res, zy.cap, zy.range, zy.rate, zy.mul, zy.blast, zy.a5, zy.a4, zy.a9, zy.sync,
# zy.pulse et 3 autres (définitions dans docs/GLOSSAIRE.md)

scoreboard players set @s zy.tier 0
execute if score @s zy.res matches 2000.. run scoreboard players set @s zy.tier 1
execute if score @s zy.res matches 6000.. run scoreboard players set @s zy.tier 2
execute if score @s zy.res matches 15000.. run scoreboard players set @s zy.tier 3
execute if score @s zy.res matches 30000.. run scoreboard players set @s zy.tier 4
execute if score @s zy.res matches 50000.. run scoreboard players set @s zy.tier 5
execute if score @s zy.res matches 80000.. run scoreboard players set @s zy.tier 6
execute if score @s zy.res matches 120000.. run scoreboard players set @s zy.tier 7
function zy:prog/gate
execute if score @s zy.tier matches 0 run scoreboard players set @s zy.cap 1
execute if score @s zy.tier matches 0 run scoreboard players set @s zy.range 16
execute if score @s zy.tier matches 0 run scoreboard players set @s zy.rate 30
execute if score @s zy.tier matches 0 run scoreboard players set @s zy.mul 10
execute if score @s zy.tier matches 0 run scoreboard players set @s zy.blast 0
execute if score @s zy.tier matches 1 run scoreboard players set @s zy.cap 2
execute if score @s zy.tier matches 1 run scoreboard players set @s zy.range 24
execute if score @s zy.tier matches 1 run scoreboard players set @s zy.rate 35
execute if score @s zy.tier matches 1 run scoreboard players set @s zy.mul 10
execute if score @s zy.tier matches 1 run scoreboard players set @s zy.blast 0
execute if score @s zy.tier matches 2 run scoreboard players set @s zy.cap 2
execute if score @s zy.tier matches 2 run scoreboard players set @s zy.range 28
execute if score @s zy.tier matches 2 run scoreboard players set @s zy.rate 40
execute if score @s zy.tier matches 2 run scoreboard players set @s zy.mul 12
execute if score @s zy.tier matches 2 run scoreboard players set @s zy.blast 0
execute if score @s zy.tier matches 3 run scoreboard players set @s zy.cap 3
execute if score @s zy.tier matches 3 run scoreboard players set @s zy.range 32
execute if score @s zy.tier matches 3 run scoreboard players set @s zy.rate 45
execute if score @s zy.tier matches 3 run scoreboard players set @s zy.mul 12
execute if score @s zy.tier matches 3 run scoreboard players set @s zy.blast 4
execute if score @s zy.tier matches 4 run scoreboard players set @s zy.cap 4
execute if score @s zy.tier matches 4 run scoreboard players set @s zy.range 40
execute if score @s zy.tier matches 4 run scoreboard players set @s zy.rate 50
execute if score @s zy.tier matches 4 run scoreboard players set @s zy.mul 15
execute if score @s zy.tier matches 4 run scoreboard players set @s zy.blast 4
execute if score @s zy.tier matches 5 run scoreboard players set @s zy.cap 4
execute if score @s zy.tier matches 5 run scoreboard players set @s zy.range 48
execute if score @s zy.tier matches 5 run scoreboard players set @s zy.rate 55
execute if score @s zy.tier matches 5 run scoreboard players set @s zy.mul 15
execute if score @s zy.tier matches 5 run scoreboard players set @s zy.blast 6
execute if score @s zy.tier matches 6 run scoreboard players set @s zy.cap 5
execute if score @s zy.tier matches 6 run scoreboard players set @s zy.range 56
execute if score @s zy.tier matches 6 run scoreboard players set @s zy.rate 60
execute if score @s zy.tier matches 6 run scoreboard players set @s zy.mul 17
execute if score @s zy.tier matches 6 run scoreboard players set @s zy.blast 6
execute if score @s zy.tier matches 7 run scoreboard players set @s zy.cap 6
execute if score @s zy.tier matches 7 run scoreboard players set @s zy.range 64
execute if score @s zy.tier matches 7 run scoreboard players set @s zy.rate 65
execute if score @s zy.tier matches 7 run scoreboard players set @s zy.mul 20
execute if score @s zy.tier matches 7 run scoreboard players set @s zy.blast 8
function zy:aug/refresh
execute if score @s zy.a5 matches 1 run scoreboard players add @s zy.cap 1
execute if score @s zy.a4 matches 1 run scoreboard players add @s zy.range 8
execute if score @s zy.a9 matches 1 run scoreboard players add @s zy.rate 15
scoreboard players operation #rate zy.tmp = @s zy.rate
execute if score @s zy.sync matches 75.. run scoreboard players add #rate zy.tmp 20
execute if score @s zy.pulse matches 1.. run scoreboard players set #rate zy.tmp 100
execute if score @s zy.oath matches 1.. run scoreboard players set #rate zy.tmp 100
execute store result storage zy:m r.r int 1 run scoreboard players get @s zy.range
execute if score @s zy.tier > @s zy.tierold run function zy:core/tier_up
execute if score @s zy.stol matches 1.. run function zy:multi/boss/cap
