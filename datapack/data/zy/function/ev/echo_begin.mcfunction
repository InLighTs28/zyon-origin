#> zy:ev/echo_begin
#
# Écho (cyan) : touche le porteur avec un paquet de l'Émetteur.
#
# Appelée par : zy:ev/start
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).
#   zy.evp     sur un sceau : phase de l'événement en cours.

tag @s add zy.evecho
scoreboard players set @s zy.evt 10
scoreboard players set @s zy.evp 0
scoreboard players set #mode zy.tmp 6
function zy:ring/recolor
function zy:msg/ev_echo
