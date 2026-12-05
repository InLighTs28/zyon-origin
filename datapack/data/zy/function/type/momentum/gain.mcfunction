attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_gain
scoreboard players operation @s zy.mgp = #ms zy.tmp
execute if score #ms zy.tmp matches 0 run return 0
scoreboard players operation #v zy.tmp = #ms zy.tmp
function zy:util/dec4
function zy:type/momentum/apply_gain with storage zy:m dec
