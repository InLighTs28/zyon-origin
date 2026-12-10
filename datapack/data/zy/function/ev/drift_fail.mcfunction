#> zy:ev/drift_fail
#
# Dérive perdue : le sceau perd de l'intégrité.
#
# Appelée par : zy:ev/tick
# Scores :
#   zy.integ   sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.

function zy:ev/clear
scoreboard players remove @s zy.integ 30
execute if score @s zy.integ matches ..4 run scoreboard players set @s zy.integ 5
particle minecraft:smoke ~ ~1 ~ 0.3 0.6 0.3 0.02 20 normal
function zy:msg/drift_fail
