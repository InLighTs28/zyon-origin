#> zy:prog/av/c4
#
# Étape n° 4 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de
# l'End, 7 Wither ou cité antique) : la marque zy.av4 si elle est atteinte maintenant.
#
# Appelée par : zy:prog/av/detect
# Scores :
#   zy.av4     étape d'aventure n° 4 (forteresse ou bastion) : 1 si atteinte. Elle ouvre le palier 4.

# étape 4 (forteresse) : atteinte maintenant ?
execute if entity @s[advancements={zy:disc/s_fortress=true}] run scoreboard players set @s zy.av4 1
execute if entity @s[advancements={zy:disc/s_bastion=true}] run scoreboard players set @s zy.av4 1
execute if score @s zy.av4 matches 1 run function zy:prog/av/open
