#> zy:network/join_relay
#
# Le porteur rejoint le réseau par un Relais (portée relayée).
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:network/spread
# Scores :
#   zy.hop     sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).

tag @s add zy.live
tag @s add zy.viarel
scoreboard players operation @s zy.hop = @e[tag=zy.live,tag=zy.s2,tag=!zy.cur,sort=nearest,limit=1] zy.hop
