#> zy:prog/av/c7
#
# Étape n° 7 de l'aventure (2 sous la couche 0, 3 Nether, 4 forteresse ou bastion, 5 fort, 6 dragon ou cité de
# l'End, 7 Wither ou cité antique) : la marque zy.av7 si elle est atteinte maintenant.
#
# Appelée par : zy:prog/av/detect
# Scores :
#   zy.av7     étape d'aventure n° 7 (Wither ou cité antique) : 1 si atteinte. Elle ouvre le palier 7.

# étape 7 (ombre) : atteinte maintenant ?
execute if entity @s[advancements={minecraft:nether/summon_wither=true}] run scoreboard players set @s zy.av7 1
execute if entity @s[advancements={zy:disc/s_ancient_city=true}] run scoreboard players set @s zy.av7 1
execute if score @s zy.av7 matches 1 run function zy:prog/av/open
