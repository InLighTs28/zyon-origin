execute if score #v1 zy.tmp matches 1000.. run scoreboard players set #v1 zy.tmp 999
execute if score #v1 zy.tmp matches ..-1 run scoreboard players set #v1 zy.tmp 0
scoreboard players operation @s zy.la2 = #v1 zy.tmp
scoreboard players operation @s zy.la2 /= #100 zy.tmp
scoreboard players operation @s zy.la1 = #v1 zy.tmp
scoreboard players operation @s zy.la1 /= #10 zy.tmp
scoreboard players operation @s zy.la1 %= #10 zy.tmp
scoreboard players operation @s zy.la0 = #v1 zy.tmp
scoreboard players operation @s zy.la0 %= #10 zy.tmp
execute if score #v2 zy.tmp matches 1000.. run scoreboard players set #v2 zy.tmp 999
execute if score #v2 zy.tmp matches ..-1 run scoreboard players set #v2 zy.tmp 0
scoreboard players operation @s zy.lb2 = #v2 zy.tmp
scoreboard players operation @s zy.lb2 /= #100 zy.tmp
scoreboard players operation @s zy.lb1 = #v2 zy.tmp
scoreboard players operation @s zy.lb1 /= #10 zy.tmp
scoreboard players operation @s zy.lb1 %= #10 zy.tmp
scoreboard players operation @s zy.lb0 = #v2 zy.tmp
scoreboard players operation @s zy.lb0 %= #10 zy.tmp
