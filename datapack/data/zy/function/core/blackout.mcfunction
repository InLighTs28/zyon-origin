#> zy:core/blackout
#
# Panne totale : Flux à zéro avec des sceaux posés. Tous les sceaux tombent et le réseau renvoie deux
# contrecoups au ZyoN.
#
# Appelée par : zy:core/pressure
# Scores :
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.

function zy:msg/blackout
execute as @e[tag=zy.owned] run function zy:seal/clear
function zy:network/backlash
function zy:network/backlash
scoreboard players set @s zy.sync 0
