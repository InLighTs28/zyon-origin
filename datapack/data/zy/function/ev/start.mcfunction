# next event: 1-2 Minecraft days of active network at first, 0.5-1 day at tier 6+
execute store result score @s zy.evcd run random value 1200..2400
execute if score @s zy.tier matches 2..3 store result score @s zy.evcd run random value 1000..2000
execute if score @s zy.tier matches 4..5 store result score @s zy.evcd run random value 800..1700
execute if score @s zy.tier matches 6.. store result score @s zy.evcd run random value 600..1200
tag @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0},sort=random,limit=1] add zy.evnew
execute unless entity @e[tag=zy.evnew,limit=1] run return 0
# pool grows with the tier: 1 spike, 2 drift (T1), 3 intrusion (T3), 4 echo (T4), 5 cascade (T6)
execute store result score #r zy.tmp run random value 1..100
scoreboard players set #k zy.tmp 1
execute if score @s zy.tier matches 1..2 if score #r zy.tmp matches 61.. run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 3 if score #r zy.tmp matches 41..70 run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 3 if score #r zy.tmp matches 71.. run scoreboard players set #k zy.tmp 3
execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 26..45 run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 46..70 run scoreboard players set #k zy.tmp 3
execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 71.. run scoreboard players set #k zy.tmp 4
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 21..35 run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 36..55 run scoreboard players set #k zy.tmp 3
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 56..75 run scoreboard players set #k zy.tmp 4
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 76.. run scoreboard players set #k zy.tmp 5
# Echo needs an Emitter, Cascade a second free bearer
execute if score #k zy.tmp matches 4 if score @s zy.etier matches 0 if score @s zy.mtier matches 0 run scoreboard players set #k zy.tmp 1
execute if score #k zy.tmp matches 5 unless entity @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0},tag=!zy.evnew,limit=1] run scoreboard players set #k zy.tmp 3
execute if score #k zy.tmp matches 1 as @e[tag=zy.evnew] run function zy:ev/spike_begin
execute if score #k zy.tmp matches 2 as @e[tag=zy.evnew] run function zy:ev/drift_begin
execute if score #k zy.tmp matches 3 as @e[tag=zy.evnew] run function zy:ev/intr_begin
execute if score #k zy.tmp matches 4 as @e[tag=zy.evnew] run function zy:ev/echo_begin
execute if score #k zy.tmp matches 5 as @e[tag=zy.evnew] run function zy:ev/casc_begin
execute if score #k zy.tmp matches 5 as @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0},tag=!zy.evnew,sort=random,limit=1] run function zy:ev/casc_begin
execute if score #k zy.tmp matches 5 run function zy:msg/ev_casc
tag @e[tag=zy.evnew] remove zy.evnew
