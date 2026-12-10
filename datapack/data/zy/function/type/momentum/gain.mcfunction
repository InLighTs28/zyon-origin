#> zy:type/momentum/gain
#
# Applique au ZyoN le bonus de vitesse (zy:momentum_gain). Les valeurs d'attribut sont décimales : util/dec4
# fabrique le texte, une macro l'injecte.
#
# Appelée par : zy:type/momentum/second
# Scores :
#   zy.mgp     Élan : vitesse de vol plané de la seconde précédente.

attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_gain
scoreboard players operation @s zy.mgp = #ms zy.tmp
execute if score #ms zy.tmp matches 0 run return 0
scoreboard players operation #v zy.tmp = #ms zy.tmp
function zy:util/dec4
function zy:type/momentum/apply_gain with storage zy:m dec
