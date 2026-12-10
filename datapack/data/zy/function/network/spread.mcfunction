#> zy:network/spread
#
# Un saut de propagation : tout porteur à portée (zy.range) d'un porteur relié, ou à portée relayée (r2) d'un
# Relais relié, rejoint le réseau. Fonction à macro : $(r) et $(r2) viennent du stockage zy:m r.
#
# Appelée par : zy:network/links

$execute as @e[tag=zy.owned,tag=!zy.live] at @s if entity @e[tag=zy.live,tag=zy.s2,tag=!zy.cur,distance=..$(r2)] run function zy:network/join_relay
$execute as @e[tag=zy.owned,tag=!zy.live] at @s if entity @e[tag=zy.live,distance=..$(r)] run function zy:network/join
