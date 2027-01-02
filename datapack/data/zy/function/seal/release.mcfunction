#> zy:seal/release
#
# Effet de rupture propre à chaque sceau (fronde de l'Élan, explosion d'Altération, rappel de l'Ancre…), avant
# de retirer le sceau.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:core/oath_end, zy:seal/shatter_logic
# Scores :
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.

scoreboard players set #tn zy.tmp 10
execute if score @s zy.ten matches 1 run scoreboard players set #tn zy.tmp 15
execute if score @s zy.ten matches 2 run scoreboard players set #tn zy.tmp 20
execute if entity @s[tag=zy.s0] run function zy:type/siphon/release
execute if entity @s[tag=zy.s1] run function zy:type/life/release
execute if entity @s[tag=zy.s2] run function zy:type/relay/release
execute if entity @s[tag=zy.s3] run function zy:type/momentum/release
execute if entity @s[tag=zy.s4] run function zy:type/alteration/burst
execute if entity @s[tag=zy.s5] run function zy:type/perception/release
execute if entity @s[tag=zy.s8] run function zy:type/perception/release
execute if entity @s[tag=zy.s6] run function zy:type/essence/release
execute if entity @s[tag=zy.s7] run function zy:type/anchor/release
playsound zy:seal.dissolve player @a ~ ~ ~ 0.9 1.5
playsound zy:seal.shatter player @a ~ ~ ~ 0.8 1.6
playsound zy:net.backlash player @a ~ ~ ~ 0.3 2
particle minecraft:flash ~ ~0.5 ~ 0 0 0 0 1 normal
particle minecraft:electric_spark ~ ~0.5 ~ 0.6 0.4 0.6 0.4 40 normal
