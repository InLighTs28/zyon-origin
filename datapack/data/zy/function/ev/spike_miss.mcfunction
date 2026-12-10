#> zy:ev/spike_miss
#
# Pic manqué : la Sync baisse.
#
# Appelée par : zy:ev/tick
# Scores :
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.

function zy:ev/clear
function zy:msg/spike_miss
scoreboard players remove @a[tag=zy.cur,limit=1] zy.sync 10
