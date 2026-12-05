function zy:ev/clear
scoreboard players remove @s zy.integ 30
execute if score @s zy.integ matches ..4 run scoreboard players set @s zy.integ 5
particle minecraft:smoke ~ ~1 ~ 0.3 0.6 0.3 0.02 20 force
function zy:msg/drift_fail
