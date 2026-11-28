execute unless score @s zy.charge matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.charge
scoreboard players set #tl zy.tmp 100
execute if score @s zy.a11 matches 1 run scoreboard players set #tl zy.tmp 200
scoreboard players set #tm zy.tmp 6000040
execute if score @s zy.cmode matches 2 run scoreboard players set #tm zy.tmp 7000040
return 1
