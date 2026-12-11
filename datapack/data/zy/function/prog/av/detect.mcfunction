#> zy:prog/av/detect
#
# Chaque seconde : vérifie les étapes de l'aventure pas encore atteintes (prog/av/c2 à c7).
#
# Appelée par : zy:prog/second
# Scores :
#   zy.av2     étape d'aventure n° 2 (sous la couche 0) : 1 si atteinte. Elle ouvre le palier 2.
#   zy.av3     étape d'aventure n° 3 (Nether) : 1 si atteinte. Elle ouvre le palier 3.
#   zy.av4     étape d'aventure n° 4 (forteresse ou bastion) : 1 si atteinte. Elle ouvre le palier 4.
#   zy.av5     étape d'aventure n° 5 (fort) : 1 si atteinte. Elle ouvre le palier 5.
#   zy.av6     étape d'aventure n° 6 (dragon ou cité de l'End) : 1 si atteinte. Elle ouvre le palier 6.
#   zy.av7     étape d'aventure n° 7 (Wither ou cité antique) : 1 si atteinte. Elle ouvre le palier 7.

# en tant que ZyoN, chaque seconde : les étapes de l'aventure (acquises pour de bon)
execute unless score @s zy.av2 matches 1 run function zy:prog/av/c2
execute unless score @s zy.av3 matches 1 run function zy:prog/av/c3
execute unless score @s zy.av4 matches 1 run function zy:prog/av/c4
execute unless score @s zy.av5 matches 1 run function zy:prog/av/c5
execute unless score @s zy.av6 matches 1 run function zy:prog/av/c6
execute unless score @s zy.av7 matches 1 run function zy:prog/av/c7
