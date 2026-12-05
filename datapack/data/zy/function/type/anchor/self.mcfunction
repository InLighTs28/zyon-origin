# your own Anchor shattered: swap places with your nearest other Anchor bearer
tag @e[tag=zy.mine,tag=zy.s7,tag=!zy.cur,sort=nearest,limit=1] add zy.ancB
execute unless entity @e[tag=zy.ancB,limit=1] run return run function zy:msg/anchor_none
advancement grant @s only zy:zyon/anchor
scoreboard players add @s zy.cost 30
particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.6 0.4 0.05 40 force
execute at @e[tag=zy.ancB,limit=1] run particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.6 0.4 0.05 40 force
function zy:type/anchor/swap
playsound zy:net.warp player @a ~ ~ ~ 1 0.6
tag @e[tag=zy.ancB] remove zy.ancB
