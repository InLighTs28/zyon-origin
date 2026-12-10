#> zy:input/charge_lost
#
# La charge est perdue (temps écoulé).
#
# Appelée par : zy:input/charge_tick
# Scores :
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).

scoreboard players set @s zy.cmode 0
function zy:msg/charge_lost
function zy:hud/state
