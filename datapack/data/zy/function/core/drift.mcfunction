#> zy:core/drift
#
# Dérive de Sync en cours (zy.drf = 1, déclenchée au hasard par core/drift_roll) : le ZyoN perd 20 de
# Résonance par seconde, sans jamais redescendre sous le seuil de son palier actuel (d'où une ligne par
# palier). Rappel au bout de 30 s. Elle s'arrête dès que la Sync remonte au-dessus de 0.
#
# Appelée par : zy:core/pressure
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.dtm     durée en secondes de la Dérive en cours (rappel à 30 s).

execute if score @s zy.tier matches 0 if score @s zy.res matches 20.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 1 if score @s zy.res matches 2020.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 2 if score @s zy.res matches 6020.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 3 if score @s zy.res matches 15020.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 4 if score @s zy.res matches 30020.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 5 if score @s zy.res matches 50020.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 6 if score @s zy.res matches 80020.. run scoreboard players remove @s zy.res 20
execute if score @s zy.tier matches 7 if score @s zy.res matches 120020.. run scoreboard players remove @s zy.res 20
scoreboard players add @s zy.dtm 1
execute if score @s zy.dtm matches 30 run function zy:msg/drift
particle minecraft:smoke ~ ~1 ~ 0.3 0.5 0.3 0.01 4
