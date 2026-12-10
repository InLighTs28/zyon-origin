#> zy:hud/chrono/drift
#
# Arc bas-gauche : allumé en rouge pendant une Dérive de Sync (il n'y a plus de compte à rebours, la Dérive
# arrive au hasard).
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.drf     1 pendant une Dérive de Sync (déclenchée au hasard, voir core/drift_roll).

execute unless score @s zy.drf matches 1 run return 0
scoreboard players set #ct zy.tmp 10
scoreboard players set #cm zy.tmp 10
scoreboard players set #cn zy.tmp 20
scoreboard players set #cr zy.tmp 0
scoreboard players set #cc zy.tmp 12
scoreboard players set #cu zy.tmp 1
scoreboard players set #ck zy.tmp 0
function zy:hud/chrono/enc
return 1
