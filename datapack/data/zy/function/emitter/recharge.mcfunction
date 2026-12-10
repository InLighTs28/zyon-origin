#> zy:emitter/recharge
#
# Avance la recharge des paquets.
#
# Appelée par : zy:emitter/tick
# Scores :
#   zy.ecd     ticks écoulés depuis le dernier paquet rechargé.

scoreboard players add @s zy.ecd 1
execute if score @s zy.ecd >= #erec zy.tmp run function zy:emitter/gain
