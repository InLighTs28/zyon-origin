#> zy:prog/av/c5
#
# Étape n° 5 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de
# l'End, 7 Wither ou cité antique) : la marque zy.av5 si elle est atteinte maintenant.
#
# Appelée par : zy:prog/av/detect
# Scores :
#   zy.av5     étape d'aventure n° 5 (fort) : 1 si atteinte. Elle ouvre le palier 5.

# étape 5 (œil) : atteinte maintenant ?
execute if entity @s[advancements={zy:disc/s_stronghold=true}] run scoreboard players set @s zy.av5 1
execute if score @s zy.av5 matches 1 run function zy:prog/av/open
