# as a bearer that sends (IN > 0)
data modify storage zy:alt fx set from entity @s active_effects
execute unless data storage zy:alt fx[0] run return 0
scoreboard players operation #ain zy.tmp = @s zy.i4
execute if score #rel zy.tmp matches 1 run scoreboard players set #ain zy.tmp 4
tag @s add zy.asrc
function zy:type/alteration/each
tag @s remove zy.asrc
