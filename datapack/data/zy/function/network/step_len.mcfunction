#> zy:network/step_len
#
# Longueur d'un pas de câble selon la distance : 40 pas au plus, quelle que soit la portée.
#
# Appelée par : zy:network/cable, zy:network/flow_link

data modify storage zy:m ls set value {st:"0.6",e:"0.8"}
execute unless entity @e[tag=zy.up,distance=..24] run data modify storage zy:m ls set value {st:"1.2",e:"0.9"}
execute unless entity @e[tag=zy.up,distance=..48] run data modify storage zy:m ls set value {st:"2.4",e:"1.5"}
execute unless entity @e[tag=zy.up,distance=..96] run data modify storage zy:m ls set value {st:"3.6",e:"2.1"}
