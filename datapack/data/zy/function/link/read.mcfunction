scoreboard players set #lt zy.tmp 9
execute if entity @s[tag=zy.s8] run scoreboard players set #lt zy.tmp 8
execute if entity @s[tag=zy.s7] run scoreboard players set #lt zy.tmp 7
execute if entity @s[tag=zy.s6] run scoreboard players set #lt zy.tmp 6
execute if entity @s[tag=zy.s5] run scoreboard players set #lt zy.tmp 5
execute if entity @s[tag=zy.s4] run scoreboard players set #lt zy.tmp 4
execute if entity @s[tag=zy.s3] run scoreboard players set #lt zy.tmp 3
execute if entity @s[tag=zy.s2] run scoreboard players set #lt zy.tmp 2
execute if entity @s[tag=zy.s1] run scoreboard players set #lt zy.tmp 1
execute if entity @s[tag=zy.s0] run scoreboard players set #lt zy.tmp 0
scoreboard players operation #li zy.tmp = @s zy.lin
scoreboard players operation #lo zy.tmp = @s zy.lout
