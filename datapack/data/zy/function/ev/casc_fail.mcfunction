#> zy:ev/casc_fail
#
# Cascade ratée : Sync et contrecoup.
#
# Appelée par : zy:ev/tick
# Scores :
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.

execute as @e[tag=zy.owned,tag=zy.evcasc] run function zy:ev/clear
scoreboard players remove @a[tag=zy.cur,limit=1] zy.sync 15
function zy:network/backlash
function zy:msg/casc_fail
