#> zy:network/cable_up
#
# Marque le nœud amont (un saut de moins) le plus proche. Macro : $(h).
#
# Appelée par : zy:network/cable, zy:network/flow_link
# Scores :
#   zy.hop     sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).

$tag @e[tag=zy.owned,tag=!zy.self,tag=!zy.dormant,scores={zy.hop=..$(h)},sort=nearest,limit=1] add zy.up
