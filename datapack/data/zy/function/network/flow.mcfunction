# animated link pulses, every 2 ticks (visible to the operator only) · colour = seal, direction = flow, state = overload / incident / fading
scoreboard players operation #par zy.tmp = #t zy.t
scoreboard players operation #par zy.tmp %= #2 zy.tmp
execute if score #par zy.tmp matches 1 run return 0
execute store result score #gt zy.tmp run time query gametime
scoreboard players operation #ph zy.tmp = #gt zy.tmp
scoreboard players operation #ph zy.tmp /= #2 zy.tmp
scoreboard players operation #ph zy.tmp %= #k8 zy.tmp
scoreboard players operation #g4 zy.tmp = #gt zy.tmp
scoreboard players operation #g4 zy.tmp %= #k4 zy.tmp
execute as @e[tag=zy.owned,tag=!zy.dormant,tag=!zy.cur] at @s run function zy:network/flow_link
execute if score #g4 zy.tmp matches 0 as @e[tag=zy.owned,tag=zy.dormant] at @s run particle minecraft:dust{color:[0.42,0.44,0.5],scale:0.7} ~ ~0.25 ~ 0.3 0.05 0.3 0 2 force @a[tag=zy.cur,limit=1]
