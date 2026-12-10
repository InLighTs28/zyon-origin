#> zy:seal/refresh
#
# Sceau déjà présent : on le rafraîchit (intégrité à 120 s) et on gagne un peu de Sync.
#
# Appelée par : zy:seal/place_check
# Scores :
#   zy.integ   sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.

execute as @e[tag=zy.tgt,limit=1] run scoreboard players set @s zy.integ 120
scoreboard players add @s zy.sync 8
execute as @e[tag=zy.tgt,limit=1] at @s run particle minecraft:electric_spark ~ ~0.3 ~ 0.4 0.1 0.4 0.2 12 normal
function zy:msg/refreshed
