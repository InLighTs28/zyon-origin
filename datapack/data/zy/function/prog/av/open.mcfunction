#> zy:prog/av/open
#
# Une étape vient d'être atteinte : le plafond peut se lever (prog/gate décide), notification si la Résonance
# était plafonnée (zy.avn).
#
# Appelée par : zy:prog/av/c2, zy:prog/av/c3, zy:prog/av/c4, zy:prog/av/c5, zy:prog/av/c6, zy:prog/av/c7
# Scores :
#   zy.avn     palier où le joueur a déjà été prévenu que sa Résonance est plafonnée (0 = à revérifier).

# une étape vient d'être atteinte : le plafond peut se lever (prog/gate décide)
execute if score @s zy.avn matches 1.. run function zy:prog/av/open_note
scoreboard players set @s zy.avn 0
