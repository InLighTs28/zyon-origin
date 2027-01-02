#> zy:type/relay/release
#
# Rupture du Relais : décharge sur les hostiles à 6 blocs, et les autres liens regagnent 30 s.
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/release

tag @s add zy.rsrc
execute as @e[tag=zy.mine,tag=!zy.rsrc] run function zy:type/relay/mend
tag @s remove zy.rsrc
scoreboard players set #rd zy.tmp 4
scoreboard players operation #rd zy.tmp *= #tn zy.tmp
scoreboard players operation #rd zy.tmp /= #10 zy.tmp
execute store result storage zy:m b.d int 1 run scoreboard players get #rd zy.tmp
execute as @e[distance=..6,type=!#zy:inert,type=!player,tag=!zy.m] run function zy:util/foe
execute as @e[distance=..6,type=!#zy:inert,type=!player,tag=!zy.m,tag=zy.foe] at @s run function zy:type/relay/arc with storage zy:m b
function zy:fx/scan/relay
particle minecraft:dust{color:[1.00,0.59,0.16],scale:1.8} ~ ~1 ~ 1.2 0.6 1.2 0 40 normal
particle minecraft:electric_spark ~ ~1 ~ 1.5 0.6 1.5 0.5 60 normal
playsound minecraft:item.trident.thunder player @a ~ ~ ~ 0.5 1.8
