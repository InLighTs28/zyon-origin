# what really flows with this bearer: tenths of the stat; #lm 1 = it receives from you
scoreboard players operation #v1 zy.tmp = @s zy.xg
execute if score #v1 zy.tmp matches 1.. run scoreboard players set #lm zy.tmp 1
execute if score #v1 zy.tmp matches ..-1 run scoreboard players operation #v1 zy.tmp *= #m1 zy.tmp
scoreboard players operation #v1 zy.tmp /= #10 zy.tmp
