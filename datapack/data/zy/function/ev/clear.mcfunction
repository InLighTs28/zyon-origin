#> zy:ev/clear
#
# Retire tous les tags d'événement du porteur.
#
# Appelée par : zy:ev/casc_fail, zy:ev/casc_hit, zy:ev/drift_fail, zy:ev/drift_ok, zy:ev/echo_miss, zy:ev/echo_ok, et 4 autres
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).

tag @s remove zy.evspike
tag @s remove zy.evintr
tag @s remove zy.evdrift
tag @s remove zy.evecho
tag @s remove zy.evcasc
scoreboard players set @s zy.evt 0
scoreboard players set #mode zy.tmp 0
function zy:ring/recolor
