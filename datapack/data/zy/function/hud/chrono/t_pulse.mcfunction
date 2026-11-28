execute unless score @s zy.pulse matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.pulse
scoreboard players set #tl zy.tmp 100
scoreboard players set #tm zy.tmp 1000020
return 1
