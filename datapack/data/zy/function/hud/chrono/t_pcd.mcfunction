execute unless score @s zy.tier matches 5.. run return 0
execute unless score @s zy.pulsecd matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.pulsecd
scoreboard players set #tl zy.tmp 600
execute if score @s zy.a12 matches 1 run scoreboard players set #tl zy.tmp 400
scoreboard players set #tm zy.tmp 4100000
return 1
