execute unless score @s zy.esskeep matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.esskeep
scoreboard players set #tl zy.tmp 200
scoreboard players set #tm zy.tmp 8000040
return 1
