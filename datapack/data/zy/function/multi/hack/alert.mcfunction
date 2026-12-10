#> zy:multi/hack/alert
#
# Prévient la victime au premier tick du piratage.
#
# Appelée par : zy:multi/hack/aim
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

execute as @a[tag=zy.z] if score @s zy.id = #ho zy.tmp at @s run function zy:multi/hack/alarm
