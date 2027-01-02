#> zy:prog/detect
#
# Surveille chaque seconde l'étape en cours (zy.ptN) de chaque Empreinte manquante. Relais : 2 porteurs
# lointains, puis un porteur dans un village, puis dans un avant-poste / chambres / manoir. Élan : monture
# rapide, nage sous la Grâce du dauphin, élytres. Altération : 2 effets, 4 effets, effet de balise ou de
# conduit. Perception : 10 monstres tués dans le noir sous la couche 0, un être invisible tué, 60 s dans une
# cité antique. Transfusion : 100 PV soignés, un animal apprivoisé soigné, un raid gagné. Ancre : perle de 30
# blocs dans le Nether, l'End, une passerelle de l'End. Chaque étape réussie appelle prog/print/trN.
#
# Exécutée en tant que et à la position du ZyoN.
#
# Appelée par : zy:prog/second
# Scores : zy.pc2, zy.pc3, zy.pc4, zy.pc5, zy.pc6, zy.pc7, zy.pr2, zy.pt2, zy.rlt, zy.pr3, zy.pt3, zy.mvh et
# 21 autres (définitions dans docs/GLOSSAIRE.md)

# as a ZyoN at itself, every second: the current stage (zy.ptN) of each Print still missing (zy_prints.py)
execute if score @s zy.pc2 matches 1.. run scoreboard players remove @s zy.pc2 1
execute if score @s zy.pc3 matches 1.. run scoreboard players remove @s zy.pc3 1
execute if score @s zy.pc4 matches 1.. run scoreboard players remove @s zy.pc4 1
execute if score @s zy.pc5 matches 1.. run scoreboard players remove @s zy.pc5 1
execute if score @s zy.pc6 matches 1.. run scoreboard players remove @s zy.pc6 1
execute if score @s zy.pc7 matches 1.. run scoreboard players remove @s zy.pc7 1
execute if score @s zy.pr2 matches 0 if score @s zy.pt2 matches 0 run tag @e[tag=zy.mine,tag=!zy.cur,distance=32..] add zy.rfar
execute if score @s zy.pr2 matches 0 if score @s zy.pt2 matches 0 as @e[tag=zy.rfar] at @s if entity @e[tag=zy.rfar,distance=32..] run tag @a[tag=zy.cur,limit=1] add zy.prg2
tag @e[tag=zy.rfar] remove zy.rfar
execute if score @s zy.pr2 matches 0 if score @s zy.pt2 matches 1 as @e[tag=zy.mine,tag=!zy.cur,distance=64..] at @s if predicate zy:prog_village run tag @a[tag=zy.cur,limit=1] add zy.prg2
execute if score @s zy.pr2 matches 0 if score @s zy.pt2 matches 2 as @e[tag=zy.mine,tag=!zy.cur,distance=64..] at @s if predicate zy:prog_keep run tag @a[tag=zy.cur,limit=1] add zy.prg2
execute if entity @s[tag=zy.prg2] run scoreboard players add @s zy.rlt 1
execute unless entity @s[tag=zy.prg2] run scoreboard players set @s zy.rlt 0
tag @s remove zy.prg2
execute if score @s zy.rlt matches 60.. run function zy:prog/print/tr2
scoreboard players set #mv zy.tmp 0
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 0 run scoreboard players operation #mv zy.tmp += @s zy.mvh
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 0 run scoreboard players operation #mv zy.tmp += @s zy.mvb
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 0 run scoreboard players operation #mv zy.tmp += @s zy.mvm
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 0 run scoreboard players operation #mv zy.tmp += @s zy.mvs
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 1 if predicate zy:fx_dolphins_grace if score @s zy.mvw matches 500.. run scoreboard players set #mv zy.tmp 800
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 2 run scoreboard players operation #mv zy.tmp += @s zy.mva
scoreboard players set @s zy.mva 0
scoreboard players set @s zy.mvh 0
scoreboard players set @s zy.mvb 0
scoreboard players set @s zy.mvm 0
scoreboard players set @s zy.mvs 0
scoreboard players set @s zy.mvw 0
execute if score #mv zy.tmp matches 800.. run scoreboard players add @s zy.mvt 1
execute unless score #mv zy.tmp matches 800.. run scoreboard players set @s zy.mvt 0
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 0 if score @s zy.mvt matches 30.. run function zy:prog/print/tr3
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 1 if score @s zy.mvt matches 20.. run function zy:prog/print/tr3
execute if score @s zy.pr3 matches 0 if score @s zy.pt3 matches 2 if score @s zy.mvt matches 30.. run function zy:prog/print/tr3
scoreboard players set #ef zy.tmp 0
execute if score @s zy.pr4 matches 0 if score @s zy.pt4 matches 0..1 store result score #ef zy.tmp run data get entity @s active_effects
scoreboard players set #eh zy.tmp 0
execute if score @s zy.pr4 matches 0 if score @s zy.pt4 matches 0..1 store result score #eh zy.tmp if data entity @s active_effects[{show_particles:0b}]
scoreboard players operation #ef zy.tmp -= #eh zy.tmp
execute if score @s zy.pr4 matches 0 if score @s zy.pt4 matches 0 if score #ef zy.tmp matches 2.. run function zy:prog/print/tr4
execute if score @s zy.pr4 matches 0 if score @s zy.pt4 matches 1 if score #ef zy.tmp matches 4.. run function zy:prog/print/tr4
execute if score @s zy.pr4 matches 0 if score @s zy.pt4 matches 2 if data entity @s active_effects[{ambient:1b}] run function zy:prog/print/tr4
execute if score @s zy.pr5 matches 0 if score @s zy.pt5 matches 0 if predicate zy:prog_dark if entity @s[y=-64,dy=63] run scoreboard players operation @s zy.dkt += @s zy.kil
scoreboard players set @s zy.kil 0
execute if score @s zy.pr5 matches 0 if score @s zy.pt5 matches 0 if score @s zy.dkt matches 10.. run function zy:prog/print/tr5
execute if score @s zy.pr5 matches 0 if score @s zy.pt5 matches 2 if predicate zy:prog_city run scoreboard players add @s zy.dkt 1
execute if score @s zy.pr5 matches 0 if score @s zy.pt5 matches 2 unless predicate zy:prog_city run scoreboard players set @s zy.dkt 0
execute if score @s zy.pr5 matches 0 if score @s zy.pt5 matches 2 if score @s zy.dkt matches 60.. run function zy:prog/print/tr5
execute if score @s zy.pr6 matches 0 if score @s zy.pt6 matches 0 if score @s zy.hlt matches 1000.. run function zy:prog/print/tr6
execute if score @s zy.pr6 matches 0 if score @s zy.pt6 matches 1 if entity @s[tag=zy.prt6] run function zy:prog/print/tr6
tag @s remove zy.prt6
execute if score @s zy.pr6 matches 0 if score @s zy.pt6 matches 2 if predicate zy:fx_hero_of_the_village run function zy:prog/print/tr6
execute if dimension minecraft:the_nether run scoreboard players set @s zy.dvn 1
execute if dimension minecraft:the_end run scoreboard players set @s zy.dve 1
execute if score @s zy.pr7 matches 0 if score @s zy.pt7 matches 1 if dimension minecraft:the_end run function zy:prog/print/tr7
execute if score @s zy.pr7 matches 0 if score @s zy.pt7 matches 2 if entity @s[advancements={minecraft:end/enter_end_gateway=true}] run function zy:prog/print/tr7
execute if score @s zy.pearl matches 1.. run function zy:prog/pearl_start
execute if score @s zy.ept matches 1.. run function zy:prog/pearl_check
