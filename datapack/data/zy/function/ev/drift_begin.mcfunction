#> zy:ev/drift_begin
#
# Dérive (violet) : reste à moins de 6 blocs du porteur pendant 5 s.
#
# Appelée par : zy:ev/start
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).
#   zy.evp     sur un sceau : phase de l'événement en cours.

tag @s add zy.evdrift
scoreboard players set @s zy.evt 10
scoreboard players set @s zy.evp 0
scoreboard players set #mode zy.tmp 5
function zy:ring/recolor
function zy:msg/ev_drift
