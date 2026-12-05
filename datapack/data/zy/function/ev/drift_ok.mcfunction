function zy:ev/clear
scoreboard players set @s zy.integ 120
scoreboard players add @a[tag=zy.cur,limit=1] zy.res 150
scoreboard players add @a[tag=zy.cur,limit=1] zy.sync 15
particle minecraft:dust{color:[0.6,0.4,1.0],scale:1.2} ~ ~1 ~ 0.4 0.8 0.4 0 30 force
function zy:msg/drift_ok
