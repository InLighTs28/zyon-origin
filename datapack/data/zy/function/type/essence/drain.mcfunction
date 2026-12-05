# you receive: each bearer gives a share of its stat, nearest first, until your cap (+6 armor, +2 attack, +6 health from tier 6)
scoreboard players set #ba zy.tmp 600
scoreboard players set #bt zy.tmp 200
scoreboard players set #bh zy.tmp 600
execute if score @s zy.tier matches ..5 run scoreboard players set #bh zy.tmp 0
execute as @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur,sort=nearest] run function zy:type/essence/take
