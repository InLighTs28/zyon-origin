#> zy:type/perception/release
#
# Rupture d'une Perception : l'être brille 10 s et est aveuglé 2 s.
#
# Appelée par : zy:seal/release
# Scores :
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.

effect clear @s minecraft:invisibility
effect give @s minecraft:glowing 10 0 true
effect give @s minecraft:blindness 2 0 true
particle dust{color:[0.25,0.91,0.91],scale:1.6} ~ ~1 ~ 0.4 0.7 0.4 0 30 normal
execute if score @s zy.ten matches 1.. as @e[distance=..8,type=!#zy:inert,type=!player,tag=!zy.m] run function zy:util/foe
execute if score @s zy.ten matches 1.. as @e[distance=..8,type=!#zy:inert,type=!player,tag=!zy.m,tag=zy.foe] run effect give @s minecraft:glowing 8 0 true
function zy:fx/scan/reveal
particle minecraft:sculk_charge_pop ~ ~1.2 ~ 0.4 0.5 0.4 0.05 24 normal
playsound minecraft:block.sculk_sensor.clicking player @a ~ ~ ~ 1.5 1.4
