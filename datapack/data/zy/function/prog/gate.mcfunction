#> zy:prog/gate
#
# Verrous d'aventure, juste après le calcul du palier (core/stats) : le palier k (2 à 7) demande l'étape
# zy.avk. Sans elle, le palier est ramené au dernier permis et la Résonance s'arrête juste sous le seuil
# suivant. Rien tant que la migration (zy.avv) n'a pas eu lieu.
#
# Appelée par : zy:core/stats
# Scores : zy.avv, zy.av2, zy.av3, zy.av4, zy.av5, zy.av6, zy.av7, zy.tier, zy.res, zy.avn (définitions dans
# docs/GLOSSAIRE.md)

# depuis core/stats, juste après le palier : le palier k (2..7) demande l'étape zy.avk ; la Résonance s'arrête juste en dessous
execute unless score @s zy.avv matches 1 run return 0
scoreboard players set #am zy.tmp 1
execute if score #am zy.tmp matches 1 if score @s zy.av2 matches 1 run scoreboard players set #am zy.tmp 2
execute if score #am zy.tmp matches 2 if score @s zy.av3 matches 1 run scoreboard players set #am zy.tmp 3
execute if score #am zy.tmp matches 3 if score @s zy.av4 matches 1 run scoreboard players set #am zy.tmp 4
execute if score #am zy.tmp matches 4 if score @s zy.av5 matches 1 run scoreboard players set #am zy.tmp 5
execute if score #am zy.tmp matches 5 if score @s zy.av6 matches 1 run scoreboard players set #am zy.tmp 6
execute if score #am zy.tmp matches 6 if score @s zy.av7 matches 1 run scoreboard players set #am zy.tmp 7
execute if score @s zy.tier <= #am zy.tmp run return 0
scoreboard players operation @s zy.tier = #am zy.tmp
execute if score #am zy.tmp matches 1 if score @s zy.res matches 6000.. run scoreboard players set @s zy.res 5999
execute if score #am zy.tmp matches 2 if score @s zy.res matches 15000.. run scoreboard players set @s zy.res 14999
execute if score #am zy.tmp matches 3 if score @s zy.res matches 30000.. run scoreboard players set @s zy.res 29999
execute if score #am zy.tmp matches 4 if score @s zy.res matches 50000.. run scoreboard players set @s zy.res 49999
execute if score #am zy.tmp matches 5 if score @s zy.res matches 80000.. run scoreboard players set @s zy.res 79999
execute if score #am zy.tmp matches 6 if score @s zy.res matches 120000.. run scoreboard players set @s zy.res 119999
execute unless score @s zy.avn = #am zy.tmp run function zy:prog/av/capped
