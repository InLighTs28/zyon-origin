execute unless score @s zy.lock matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.lock
scoreboard players set #tl zy.tmp 1200
execute if score @s zy.a13 matches 1 run scoreboard players set #tl zy.tmp 600
scoreboard players set #tm zy.tmp 3000060
return 1
