#> zy:prog/detect
#
# Surveille les Empreintes qui manquent encore, chaque seconde : chacune est liée à une action du joueur
# (élytres ou cheval 15 s, 3 potions, Cité antique 60 s, 40 PV soignés, perle à 30 blocs…).
#
# Exécutée en tant que et à la position du ZyoN.
#
# Appelée par : zy:prog/second
# Scores : zy.pr2, zy.mva, zy.mvh, zy.mvb, zy.mvm, zy.mvs, zy.mvt, zy.pr3, zy.pr4, zy.pr5, zy.dkt, zy.pr6 et 6
# autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN, sur lui-même, chaque seconde : surveille les Empreintes qui manquent encore (zy_prints.py)
execute if score @s zy.pr2 matches 0 as @e[tag=zy.mine,tag=!zy.cur] at @s if entity @e[tag=zy.mine,tag=!zy.cur,distance=10..] run tag @a[tag=zy.cur,limit=1] add zy.prg2
execute if entity @s[tag=zy.prg2] run function zy:prog/print/g2
tag @s remove zy.prg2
scoreboard players set #mv zy.tmp 0
scoreboard players operation #mv zy.tmp += @s zy.mva
scoreboard players operation #mv zy.tmp += @s zy.mvh
scoreboard players operation #mv zy.tmp += @s zy.mvb
scoreboard players operation #mv zy.tmp += @s zy.mvm
scoreboard players operation #mv zy.tmp += @s zy.mvs
scoreboard players set @s zy.mva 0
scoreboard players set @s zy.mvh 0
scoreboard players set @s zy.mvb 0
scoreboard players set @s zy.mvm 0
scoreboard players set @s zy.mvs 0
execute if score #mv zy.tmp matches 800.. run scoreboard players add @s zy.mvt 1
execute unless score #mv zy.tmp matches 800.. run scoreboard players set @s zy.mvt 0
execute if score @s zy.pr3 matches 0 if score @s zy.mvt matches 15.. run function zy:prog/print/g3
execute store result score #ef zy.tmp run data get entity @s active_effects
scoreboard players set #eh zy.tmp 0
execute store result score #eh zy.tmp if data entity @s active_effects[{show_particles:0b}]
scoreboard players operation #ef zy.tmp -= #eh zy.tmp
execute if score @s zy.pr4 matches 0 if score #ef zy.tmp matches 3.. run function zy:prog/print/g4
execute if score @s zy.pr5 matches 0 if predicate zy:prog_dark run scoreboard players add @s zy.dkt 1
execute if score @s zy.pr5 matches 0 if score @s zy.dkt matches 60.. run function zy:prog/print/g5
execute if score @s zy.pr6 matches 0 if score @s zy.hlt matches 400.. run function zy:prog/print/g6
execute if dimension minecraft:the_nether run scoreboard players set @s zy.dvn 1
execute if dimension minecraft:the_end run scoreboard players set @s zy.dve 1
execute if score @s zy.pr7 matches 0 if score @s zy.dvn matches 1 if score @s zy.dve matches 1 run function zy:prog/print/g7
execute if score @s zy.pearl matches 1.. run function zy:prog/pearl_start
execute if score @s zy.ept matches 1.. run function zy:prog/pearl_check
