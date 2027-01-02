#> zy:prog/second
#
# Progression, chaque seconde : migration unique des anciens ZyoN, remboursement unique de l'arbre, détection
# des Empreintes, exploration, usure du Siphon.
#
# Exécutée en tant que le ZyoN, depuis core/second.
#
# Appelée par : zy:core/second
# Scores : zy.prv, zy.trv, zy.spreset, zy.avv, zy.rtk, zy.rtu, zy.res, zy.sact, zy.sst, zy.sid, zy.sdim,
# zy.rlast et 1 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN, chaque seconde (core/second ; zy_prints.py)
execute unless score @s zy.prv matches 1.. run function zy:prog/migrate
execute unless score @s zy.trv matches 1.. run function zy:prog/tree1
execute if score @s zy.trv matches 1 if score @s zy.spreset matches 0 run function zy:prog/tree2
execute unless score @s zy.avv matches 1 run function zy:prog/av/migrate
function zy:prog/av/detect
function zy:prog/detect
execute unless score @s zy.rtk matches 1 run function zy:prog/key_intro
execute unless score @s zy.rtu matches 1 if score @s zy.res matches 1.. run function zy:prog/res_intro
execute if score @s zy.sact matches 1 run scoreboard players add @s zy.sst 1
execute if score @s zy.sact matches 1 run scoreboard players set @s zy.sid 0
execute unless score @s zy.sact matches 1 run scoreboard players set @s zy.sst 0
execute unless score @s zy.sact matches 1 if score @s zy.sdim matches 1.. run scoreboard players add @s zy.sid 1
execute if score @s zy.sst matches 60.. run function zy:prog/wear_up
execute if score @s zy.sid matches 60.. run function zy:prog/wear_rest
scoreboard players operation #og zy.tmp = @s zy.res
scoreboard players operation #og zy.tmp -= @s zy.rlast
scoreboard players operation #og zy.tmp -= @s zy.sgs
execute if score #og zy.tmp matches 25.. if score @s zy.sdim matches 1.. run function zy:prog/wear_down
scoreboard players operation @s zy.rlast = @s zy.res
scoreboard players set @s zy.sgs 0
scoreboard players set @s zy.sact 0
