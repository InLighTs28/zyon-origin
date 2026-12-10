#> zy:ev/casc_begin
#
# Cascade (rose) : deux porteurs à toucher en moins de 15 s.
#
# Appelée par : zy:ev/start
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).
#   zy.evp     sur un sceau : phase de l'événement en cours.

tag @s add zy.evcasc
scoreboard players set @s zy.evt 15
scoreboard players set @s zy.evp 0
scoreboard players set #mode zy.tmp 7
function zy:ring/recolor
