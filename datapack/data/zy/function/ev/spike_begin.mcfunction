#> zy:ev/spike_begin
#
# Pic de signal (or) : touche le porteur avec une main chargée avant 10 s.
#
# Appelée par : zy:ev/start
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).

tag @s add zy.evspike
scoreboard players set @s zy.evt 10
scoreboard players set #mode zy.tmp 4
function zy:ring/recolor
function zy:msg/ev_spike
