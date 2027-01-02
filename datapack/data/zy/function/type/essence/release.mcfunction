#> zy:type/essence/release
#
# Rupture de la Transfusion : les bonus restent 10 s, 15 ou 20 s si le lien était tendu.
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/release
# Scores :
#   zy.esskeep Transfusion : ticks restants des bonus gardés après le retrait du sceau.

scoreboard players set #k zy.tmp 20
scoreboard players operation #k zy.tmp *= #tn zy.tmp
scoreboard players operation @a[tag=zy.cur,limit=1] zy.esskeep = #k zy.tmp
function zy:fx/scan/essence
particle minecraft:dust{color:[1.00,0.78,0.22],scale:1.8} ~ ~1 ~ 0.5 0.7 0.5 0 40 normal
particle minecraft:wax_on ~ ~1 ~ 0.4 0.7 0.4 2 24 normal
execute at @a[tag=zy.cur,limit=1] run particle minecraft:totem_of_undying ~ ~1 ~ 0.4 0.6 0.4 0.25 24 normal
playsound minecraft:block.beacon.power_select player @a ~ ~ ~ 0.8 1.6
