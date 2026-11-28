execute unless score @s zy.hrdy matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.hrdy
scoreboard players set #tl zy.tmp 20
scoreboard players set #tm zy.tmp 5100000
return 1
