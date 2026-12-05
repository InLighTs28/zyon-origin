# the bearer in sight carries several seals: show the next one, on its first gauge
scoreboard players add @s zy.lpk 1
scoreboard players set @s zy.tsel 1
playsound zy:ui.tick player @s ~ ~ ~ 0.7 0.9
playsound zy:ui.blip player @s ~ ~ ~ 0.4 1.6
execute if entity @s[tag=zy.cur] run return run function zy:link/aim
tag @s add zy.cur
function zy:link/aim
tag @s remove zy.cur
