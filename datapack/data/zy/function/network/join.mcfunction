#> zy:network/join
#
# Le porteur rejoint le réseau : son nombre de sauts = celui du voisin relié le plus proche + 1.
#
# Exécutée en tant que le porteur qui rejoint.
#
# Appelée par : zy:multi/react/far, zy:network/spread
# Scores :
#   zy.hop     sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).

tag @s add zy.self
tag @s add zy.live
scoreboard players operation @s zy.hop = @e[tag=zy.live,tag=!zy.self,sort=nearest,limit=1] zy.hop
scoreboard players add @s zy.hop 1
tag @s remove zy.self
