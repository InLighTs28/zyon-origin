# tier 7 shatter: the bearer's harmful effects burst onto every living being within 4 blocks (not you)
scoreboard players set #rel zy.tmp 1
scoreboard players set #amode zy.tmp 0
execute positioned ~ ~ ~ as @e[distance=..4,tag=!zy.cur,type=!#zy:inert] if data entity @s Health run tag @s add zy.arx
function zy:type/alteration/source
tag @e[tag=zy.arx] remove zy.arx
scoreboard players set #rel zy.tmp 0
particle dust{color:[0.38,0.86,0.38],scale:1.6} ~ ~1 ~ 2 0.5 2 0 60 force
playsound zy:seal.shatter player @a ~ ~ ~ 1 0.9
