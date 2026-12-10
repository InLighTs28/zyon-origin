#> zy:ring/offset_zero
#
# Annule le décalage vertical.
#
# Appelée par : zy:ring/loose
# Scores :
#   zy.off     sur un anneau : décalage vertical déjà appliqué, pour ne le recalculer que s'il change.

scoreboard players set @s zy.off 0
data merge entity @s {transformation:{translation:[0f,0f,0f]}}
