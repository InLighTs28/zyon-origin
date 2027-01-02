#> zy:prog/av/c6
#
# Étape n° 6 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de
# l'End, 7 Wither ou cité antique) : la marque zy.av6 si elle est atteinte maintenant.
#
# Appelée par : zy:prog/av/detect
# Scores :
#   zy.av6     étape d'aventure n° 6 (dragon ou cité de l'End) : 1 si atteinte. Elle ouvre le palier 6.

# étape 6 (vide) : atteinte maintenant ?
execute if entity @s[advancements={minecraft:end/kill_dragon=true}] run scoreboard players set @s zy.av6 1
execute if entity @s[advancements={zy:disc/s_end_city=true}] run scoreboard players set @s zy.av6 1
execute if score @s zy.av6 matches 1 run function zy:prog/av/open
