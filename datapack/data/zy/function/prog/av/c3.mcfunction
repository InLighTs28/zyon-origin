#> zy:prog/av/c3
#
# Étape n° 3 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de
# l'End, 7 Wither ou cité antique) : la marque zy.av3 si elle est atteinte maintenant.
#
# Appelée par : zy:prog/av/detect
# Scores :
#   zy.av3     étape d'aventure n° 3 (Nether) : 1 si atteinte. Elle ouvre le palier 3.

# étape 3 (Nether) : atteinte maintenant ?
execute if dimension minecraft:the_nether run scoreboard players set @s zy.av3 1
execute if score @s zy.av3 matches 1 run function zy:prog/av/open
