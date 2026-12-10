#> zy:ring/dying
#
# Compte à rebours avant de supprimer l'anneau éclaté.
#
# Appelée par : zy:ring/follow
# Scores :
#   zy.age     sur un anneau ou un effet : âge ou durée restante en ticks.

scoreboard players remove @s zy.age 1
execute if score @s zy.age matches ..0 run kill @s
