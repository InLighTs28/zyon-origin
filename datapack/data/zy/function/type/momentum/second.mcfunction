# as the ZyoN, every second: each Momentum bearer gives up to 30 % of its speed (x efficiency x IN/4), you gain it,
# nearest first, up to +0.03 (+30 % of a player's walking speed)
scoreboard players set #bs zy.tmp 300
scoreboard players set #ms zy.tmp 0
execute as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,sort=nearest] run function zy:type/momentum/take
execute unless score #ms zy.tmp = @s zy.mgp run function zy:type/momentum/gain
