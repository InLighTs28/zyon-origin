# you are sealed with Transfusion yourself: you GIVE. Pool = your own stat x network rate x your IN/4, shared between your
# other Transfusion bearers, nearest first, each up to +6 armor / +2 attack / +6 health (x its IN/4 x efficiency)
execute store result score #pa zy.tmp run attribute @s minecraft:generic.armor get 100
execute store result score #pt zy.tmp run attribute @s minecraft:generic.attack_damage get 100
execute store result score #ph zy.tmp run attribute @s minecraft:generic.max_health get 100
scoreboard players operation #pa zy.tmp -= @s zy.earm
scoreboard players operation #pt zy.tmp -= @s zy.eatk
scoreboard players operation #ph zy.tmp -= @s zy.ehp
# you never go below 1 heart of max health or 1 attack
scoreboard players remove #ph zy.tmp 200
scoreboard players remove #pt zy.tmp 100
scoreboard players operation #pa zy.tmp *= #rate zy.tmp
scoreboard players operation #pa zy.tmp /= #100 zy.tmp
scoreboard players operation #pa zy.tmp *= @s zy.i6
scoreboard players operation #pa zy.tmp /= #k4 zy.tmp
execute if score #pa zy.tmp matches ..-1 run scoreboard players set #pa zy.tmp 0
scoreboard players operation #pt zy.tmp *= #rate zy.tmp
scoreboard players operation #pt zy.tmp /= #100 zy.tmp
scoreboard players operation #pt zy.tmp *= @s zy.i6
scoreboard players operation #pt zy.tmp /= #k4 zy.tmp
execute if score #pt zy.tmp matches ..-1 run scoreboard players set #pt zy.tmp 0
scoreboard players operation #ph zy.tmp *= #rate zy.tmp
scoreboard players operation #ph zy.tmp /= #100 zy.tmp
scoreboard players operation #ph zy.tmp *= @s zy.i6
scoreboard players operation #ph zy.tmp /= #k4 zy.tmp
execute if score #ph zy.tmp matches ..-1 run scoreboard players set #ph zy.tmp 0
execute if score @s zy.tier matches ..5 run scoreboard players set #ph zy.tmp 0
execute as @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur,sort=nearest] run function zy:type/essence/give
