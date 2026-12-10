#> zy:ring/offset
#
# Applique un décalage vertical à l'anneau (via util/dec_signed et une macro).
#
# Appelée par : zy:ring/seat
# Scores :
#   zy.off     sur un anneau : décalage vertical déjà appliqué, pour ne le recalculer que s'il change.

scoreboard players operation @s zy.off = #vy zy.tmp
scoreboard players operation #v zy.tmp = #vy zy.tmp
function zy:util/dec_signed
function zy:ring/offset_apply with storage zy:m dec
