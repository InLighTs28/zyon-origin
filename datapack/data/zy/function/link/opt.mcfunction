# V + primary key, or the OPTION gauge: option of the seal in sight (network overload when nothing is in sight)
execute if entity @s[tag=zy.cur] run return run function zy:link/opt_do
scoreboard players set #dir zy.tmp 1
tag @s add zy.cur
function zy:link/opt_do
tag @s remove zy.cur
