#> zy:prog/av/c2
#
# Étape n° 2 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de
# l'End, 7 Wither ou cité antique) : la marque zy.av2 si elle est atteinte maintenant.
#
# Appelée par : zy:prog/av/detect
# Scores :
#   zy.av2     étape d'aventure n° 2 (sous la couche 0) : 1 si atteinte. Elle ouvre le palier 2.

# étape 2 (profondeurs) : atteinte maintenant ?
execute if dimension minecraft:overworld if entity @s[y=-64,dy=63] run scoreboard players set @s zy.av2 1
execute if score @s zy.av2 matches 1 run function zy:prog/av/open
