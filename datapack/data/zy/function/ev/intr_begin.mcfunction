#> zy:ev/intr_begin
#
# Intrusion Oméga (rouge) : touche le porteur avant 10 s ou le sceau saute.
#
# Appelée par : zy:ev/start
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).

tag @s add zy.evintr
scoreboard players set @s zy.evt 10
scoreboard players set #mode zy.tmp 1
function zy:ring/recolor
function zy:msg/ev_intr
