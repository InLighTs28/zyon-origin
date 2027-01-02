#> zy:seal/clear
#
# Retire complètement tous les sceaux d'un être : tags, scores, effets, anneaux. C'est la fonction de
# nettoyage à appeler dans tous les cas de fin.
#
# Exécutée en tant que l'être.
#
# Appelée par : zy:core/blackout, zy:core/death, zy:core/oath_end, zy:core/remove, zy:core/sever, zy:debug/reset, et 12 autres
# Scores : zy.ten, zy.gv0, zy.owner, zy.mom, zy.over, zy.acc, zy.given, zy.stack, zy.evt, zy.integ, zy.lin,
# zy.lout et 12 autres (définitions dans docs/GLOSSAIRE.md)

tag @s remove zy.s0
tag @s remove zy.s1
tag @s remove zy.s2
tag @s remove zy.s3
tag @s remove zy.s4
tag @s remove zy.s5
tag @s remove zy.s6
tag @s remove zy.s7
tag @s remove zy.s8
tag @s remove zy.m
tag @s remove zy.chn
tag @s remove zy.foe
scoreboard players reset @s zy.ten
scoreboard players reset @s zy.gv0
execute if entity @s[tag=zy.keep] run function zy:seal/unkeep
tag @s remove zy.mine
function zy:ring/burst_all
tag @s remove zy.dormant
tag @s remove zy.owned
scoreboard players reset @s zy.owner
scoreboard players set @s zy.mom 0
scoreboard players set @s zy.over 0
scoreboard players set @s zy.acc 0
scoreboard players add @s zy.given 0
scoreboard players set @s zy.stack 0
execute if entity @s[tag=zy.ghosted] run function zy:type/perception/clean
tag @s remove zy.evspike
tag @s remove zy.evintr
tag @s remove zy.evdrift
tag @s remove zy.evecho
tag @s remove zy.evcasc
scoreboard players reset @s zy.evt
scoreboard players reset @s zy.integ
scoreboard players reset @s zy.lin
scoreboard players reset @s zy.lout
scoreboard players reset @s zy.tpk
tag @s remove zy.far
tag @s remove zy.glide
scoreboard players reset @s zy.i0
scoreboard players reset @s zy.i1
scoreboard players reset @s zy.o1
scoreboard players reset @s zy.i3
scoreboard players reset @s zy.o3
scoreboard players reset @s zy.i4
scoreboard players reset @s zy.o4
scoreboard players reset @s zy.o5
scoreboard players reset @s zy.i6
scoreboard players reset @s zy.mm
scoreboard players reset @s zy.xs
function zy:type/essence/unbear
