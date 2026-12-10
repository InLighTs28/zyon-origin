#> zy:util/dec_signed
#
# Comme util/dec, mais accepte les nombres négatifs.
#
# Appelée par : zy:ring/offset, zy:type/essence/bset, zy:type/essence/update/arm, zy:type/essence/update/atk, zy:type/essence/update/hp

scoreboard players set #neg zy.tmp 0
execute if score #v zy.tmp matches ..-1 run scoreboard players set #neg zy.tmp 1
execute if score #neg zy.tmp matches 1 run scoreboard players operation #v zy.tmp *= #m1 zy.tmp
function zy:util/dec
execute if score #neg zy.tmp matches 1 run function zy:util/dec_neg with storage zy:m dec
