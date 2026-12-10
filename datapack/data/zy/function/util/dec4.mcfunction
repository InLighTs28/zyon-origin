#> zy:util/dec4
#
# Même conversion avec 4 décimales (#v en dix-millièmes).
#
# Appelée par : zy:type/momentum/drain, zy:type/momentum/gain

# #v (dix-millièmes, >= 0) -> stockage zy:m dec.s
scoreboard players set #k zy.tmp 10000
scoreboard players operation #w zy.tmp = #v zy.tmp
scoreboard players operation #w zy.tmp /= #k zy.tmp
scoreboard players operation #f zy.tmp = #v zy.tmp
scoreboard players operation #f zy.tmp %= #k zy.tmp
execute store result storage zy:m dec.w int 1 run scoreboard players get #w zy.tmp
execute store result storage zy:m dec.f int 1 run scoreboard players get #f zy.tmp
execute if score #f zy.tmp matches ..9 run return run function zy:util/dec4_p3 with storage zy:m dec
execute if score #f zy.tmp matches ..99 run return run function zy:util/dec4_p2 with storage zy:m dec
execute if score #f zy.tmp matches ..999 run return run function zy:util/dec4_p1 with storage zy:m dec
function zy:util/dec4_p0 with storage zy:m dec
