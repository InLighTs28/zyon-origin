#> zy:prog/detect
#
# Surveille les Empreintes qui manquent encore, chaque seconde : chacune est liée à un exploit du joueur (2
# porteurs à 48 blocs de toi et l'un de l'autre pendant 60 s, élytres ou cheval 30 s, 4 effets, noir 3 min,
# 100 PV soignés, perle à 30 blocs après le Nether). Chaque exploit réussi appelle prog/print/trN (une trace).
# Décompte aussi les recharges zy.pcN et zy.pcg (1 h de jeu entre deux traces).
#
# Exécutée en tant que et à la position du ZyoN.
#
# Appelée par : zy:prog/second
# Scores : zy.pc2, zy.pc3, zy.pc4, zy.pc5, zy.pc6, zy.pc7, zy.pcg, zy.pr2, zy.rlt, zy.mva, zy.mvh, zy.mvb et
# 13 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN, sur lui-même, chaque seconde : surveille les Empreintes qui manquent encore (zy_prints.py)
execute if score @s zy.pc2 matches 1.. run scoreboard players remove @s zy.pc2 1
execute if score @s zy.pc3 matches 1.. run scoreboard players remove @s zy.pc3 1
execute if score @s zy.pc4 matches 1.. run scoreboard players remove @s zy.pc4 1
execute if score @s zy.pc5 matches 1.. run scoreboard players remove @s zy.pc5 1
execute if score @s zy.pc6 matches 1.. run scoreboard players remove @s zy.pc6 1
execute if score @s zy.pc7 matches 1.. run scoreboard players remove @s zy.pc7 1
execute if score @s zy.pcg matches 1.. run scoreboard players remove @s zy.pcg 1
execute if score @s zy.pr2 matches 0 run tag @e[tag=zy.mine,tag=!zy.cur,distance=48..] add zy.rfar
execute if score @s zy.pr2 matches 0 as @e[tag=zy.rfar] at @s if entity @e[tag=zy.rfar,distance=48..] run tag @a[tag=zy.cur,limit=1] add zy.prg2
tag @e[tag=zy.rfar] remove zy.rfar
execute if entity @s[tag=zy.prg2] run scoreboard players add @s zy.rlt 1
execute unless entity @s[tag=zy.prg2] run scoreboard players set @s zy.rlt 0
tag @s remove zy.prg2
execute if score @s zy.rlt matches 60.. run function zy:prog/print/tr2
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
execute if score @s zy.pr3 matches 0 if score @s zy.mvt matches 30.. run function zy:prog/print/tr3
execute store result score #ef zy.tmp run data get entity @s active_effects
scoreboard players set #eh zy.tmp 0
execute store result score #eh zy.tmp if data entity @s active_effects[{show_particles:0b}]
scoreboard players operation #ef zy.tmp -= #eh zy.tmp
execute if score @s zy.pr4 matches 0 if score #ef zy.tmp matches 4.. run function zy:prog/print/tr4
execute if score @s zy.pr5 matches 0 if predicate zy:prog_dark run scoreboard players add @s zy.dkt 1
execute if score @s zy.pr5 matches 0 if score @s zy.dkt matches 180.. run function zy:prog/print/tr5
execute if score @s zy.pr6 matches 0 if score @s zy.hlt matches 1000.. run function zy:prog/print/tr6
execute if dimension minecraft:the_nether run scoreboard players set @s zy.dvn 1
execute if dimension minecraft:the_end run scoreboard players set @s zy.dve 1
execute if score @s zy.pearl matches 1.. run function zy:prog/pearl_start
execute if score @s zy.ept matches 1.. run function zy:prog/pearl_check
