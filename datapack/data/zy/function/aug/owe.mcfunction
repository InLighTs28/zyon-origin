#> zy:aug/owe
#
# Il manque des points d'augmentation au joueur : les ajoute à sa réserve et l'en informe.
#
# Appelée par : zy:aug/points
# Scores :
#   zy.spgiven points d'augmentation déjà donnés.
#   zy.sppend  points d'augmentation à dépenser.

scoreboard players operation #d zy.tmp = #exp zy.tmp
scoreboard players operation #d zy.tmp -= @s zy.spgiven
scoreboard players operation @s zy.sppend += #d zy.tmp
scoreboard players operation @s zy.spgiven = #exp zy.tmp
function zy:msg/points
