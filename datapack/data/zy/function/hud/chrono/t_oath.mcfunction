execute unless score @s zy.oath matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.oath
scoreboard players set #tl zy.tmp 160
scoreboard players set #tm zy.tmp 2000040
return 1
