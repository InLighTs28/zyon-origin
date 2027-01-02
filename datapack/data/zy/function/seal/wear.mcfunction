#> zy:seal/wear
#
# Usure d'un sceau, chaque seconde : l'intégrité baisse (deux fois plus vite pendant la Dérive) ; à 20 s,
# avertissement ; à 0, effondrement. Les premières lignes donnent leur valeur par défaut aux canaux qui
# n'existent pas encore.
#
# Exécutée en tant que chaque porteur actif.
#
# Appelée par : zy:core/pressure
# Scores : zy.integ, zy.i0, zy.i1, zy.o1, zy.i3, zy.o3, zy.i4, zy.o4, zy.o5, zy.i6, zy.mm, zy.xs (définitions
# dans docs/GLOSSAIRE.md)

execute unless score @s zy.integ matches -100000.. run scoreboard players set @s zy.integ 120
execute unless entity @s[tag=zy.chn] run function zy:seal/chan
execute unless score @s zy.i0 matches 0.. run scoreboard players set @s zy.i0 4
execute unless score @s zy.i1 matches 0.. run scoreboard players set @s zy.i1 4
execute unless score @s zy.o1 matches 0.. run scoreboard players set @s zy.o1 4
execute unless score @s zy.i3 matches 0.. run scoreboard players set @s zy.i3 4
execute unless score @s zy.o3 matches 0.. run scoreboard players set @s zy.o3 4
execute unless score @s zy.i4 matches 0.. run scoreboard players set @s zy.i4 4
execute unless score @s zy.o4 matches 0.. run scoreboard players set @s zy.o4 4
execute unless score @s zy.o5 matches 0.. run scoreboard players set @s zy.o5 4
execute unless score @s zy.i6 matches 0.. run scoreboard players set @s zy.i6 4
execute unless score @s zy.mm matches 0.. run scoreboard players set @s zy.mm 0
execute unless score @s zy.xs matches 0.. run scoreboard players set @s zy.xs 0
scoreboard players remove @s zy.integ 1
execute if score #idle zy.tmp matches 1 run scoreboard players remove @s zy.integ 1
execute if score @s zy.integ matches 20 run function zy:msg/unstable
execute if score @s zy.integ matches 1..20 run particle minecraft:dust{color:[1.0,0.75,0.2],scale:0.8} ~ ~0.15 ~ 0.4 0 0.4 0 3 normal
execute if score @s zy.integ matches ..0 run function zy:network/collapse
