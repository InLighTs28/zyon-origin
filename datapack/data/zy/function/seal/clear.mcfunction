tag @s remove zy.s0
tag @s remove zy.s1
tag @s remove zy.s2
tag @s remove zy.s3
tag @s remove zy.s4
tag @s remove zy.s5
tag @s remove zy.s6
tag @s remove zy.s7
tag @s remove zy.s8
tag @s remove zy.m
tag @s remove zy.mine
function zy:ring/burst_all
tag @s remove zy.dormant
tag @s remove zy.owned
scoreboard players reset @s zy.owner
scoreboard players set @s zy.mom 0
scoreboard players set @s zy.over 0
scoreboard players set @s zy.acc 0
scoreboard players set @s zy.given 0
scoreboard players set @s zy.stack 0
execute if entity @s[tag=zy.ghosted] run function zy:type/perception/clean
tag @s remove zy.evspike
tag @s remove zy.evintr
tag @s remove zy.evdrift
tag @s remove zy.evecho
tag @s remove zy.evcasc
scoreboard players reset @s zy.evt
scoreboard players reset @s zy.integ
scoreboard players reset @s zy.lin
scoreboard players reset @s zy.lout
scoreboard players reset @s zy.i0
scoreboard players reset @s zy.i1
scoreboard players reset @s zy.o1
scoreboard players reset @s zy.i3
scoreboard players reset @s zy.o3
scoreboard players reset @s zy.i4
scoreboard players reset @s zy.o4
scoreboard players reset @s zy.o5
scoreboard players reset @s zy.i6
scoreboard players reset @s zy.mm
scoreboard players reset @s zy.xs
function zy:type/essence/unbear
