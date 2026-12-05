attribute @s minecraft:generic.max_health modifier remove zy:essence_health
scoreboard players operation @s zy.ehp = #th zy.tmp
scoreboard players operation #v zy.tmp = #th zy.tmp
execute if score #v zy.tmp matches 0 run return 0
function zy:util/dec_signed
function zy:type/essence/apply/hp with storage zy:m dec
