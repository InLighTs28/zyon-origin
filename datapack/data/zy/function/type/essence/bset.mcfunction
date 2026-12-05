# as a bearer: its Transfusion modifier becomes #new hundredths (negative = it gives) on the stat zy.xs
attribute @s minecraft:generic.armor modifier remove zy:tx_armor
attribute @s minecraft:generic.attack_damage modifier remove zy:tx_attack
attribute @s minecraft:generic.max_health modifier remove zy:tx_health
scoreboard players operation @s zy.xg = #new zy.tmp
execute if score #new zy.tmp matches 0 run return 0
scoreboard players operation #v zy.tmp = #new zy.tmp
function zy:util/dec_signed
execute if score @s zy.xs matches 0 run function zy:type/essence/apply/tx_armor with storage zy:m dec
execute if score @s zy.xs matches 1 run function zy:type/essence/apply/tx_attack with storage zy:m dec
execute if score @s zy.xs matches 2 run function zy:type/essence/apply/tx_health with storage zy:m dec
