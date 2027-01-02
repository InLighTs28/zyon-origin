#> zy:type/momentum/release
#
# Rupture de l'Élan : le porteur est soulevé, puis projeté à partir du palier 4.
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/release
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr3     Empreinte n° 3 (Élan) : 1 si obtenue. Elle débloque ce sceau.
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.

execute if score @a[tag=zy.cur,limit=1] zy.tier matches 4.. if score @a[tag=zy.cur,limit=1] zy.pr3 matches 1 run function zy:type/momentum/sling
execute unless score @a[tag=zy.cur,limit=1] zy.tier matches 4.. run effect give @s minecraft:levitation 1 6 true
execute if score @s zy.ten matches 2 run effect give @s minecraft:levitation 1 9 true
function zy:fx/scan/momentum
particle minecraft:dust{color:[0.25,0.61,1.00],scale:1.8} ~ ~1 ~ 0.5 0.7 0.5 0 40 normal
particle minecraft:gust ~ ~0.5 ~ 0.3 0.2 0.3 0 3 normal
particle minecraft:cloud ~ ~0.2 ~ 0.4 0.1 0.4 0.2 20 normal
playsound minecraft:entity.breeze.wind_burst player @a ~ ~ ~ 1 1.2
