attribute @s minecraft:generic.armor modifier remove zy:essence_armor
scoreboard players operation @s zy.earm = #ta zy.tmp
scoreboard players operation #v zy.tmp = #ta zy.tmp
execute if score #v zy.tmp matches 0 run return 0
function zy:util/dec_signed
function zy:type/essence/apply/arm with storage zy:m dec
