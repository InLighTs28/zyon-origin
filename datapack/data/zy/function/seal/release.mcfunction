#> zy:seal/release
#
# Effet de rupture propre à chaque sceau (fronde de l'Élan, explosion d'Altération, rappel de l'Ancre…), avant
# de retirer le sceau.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:core/oath_end, zy:seal/shatter_logic
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr3     Empreinte n° 3 (Élan) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pr4     Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.
#   zy.esskeep Transfusion : ticks restants des bonus gardés après le retrait du sceau.

execute if entity @s[tag=zy.s1] run function zy:type/life/release
execute if entity @s[tag=zy.s3] run particle dust{color:[0.25,0.61,1.00],scale:1.6} ~ ~1 ~ 0.5 0.5 0.5 0 40 normal
execute if entity @s[tag=zy.s3] if score @a[tag=zy.cur,limit=1] zy.tier matches 4.. if score @a[tag=zy.cur,limit=1] zy.pr3 matches 1 run function zy:type/momentum/sling
execute if entity @s[tag=zy.s4] if score @a[tag=zy.cur,limit=1] zy.tier matches 7.. if score @a[tag=zy.cur,limit=1] zy.pr4 matches 1 run function zy:type/alteration/release
execute if entity @s[tag=zy.s5] run function zy:type/perception/release
execute if entity @s[tag=zy.s8] run function zy:type/perception/release
execute if entity @s[tag=zy.s6] run scoreboard players set @a[tag=zy.cur,limit=1] zy.esskeep 200
execute if entity @s[tag=zy.s7] run function zy:type/anchor/release
playsound zy:seal.dissolve player @a ~ ~ ~ 0.9 1.5
playsound zy:seal.shatter player @a ~ ~ ~ 0.8 1.6
playsound zy:net.backlash player @a ~ ~ ~ 0.3 2
particle minecraft:flash ~ ~0.5 ~ 0 0 0 0 1 normal
particle minecraft:electric_spark ~ ~0.5 ~ 0.6 0.4 0.6 0.4 40 normal
