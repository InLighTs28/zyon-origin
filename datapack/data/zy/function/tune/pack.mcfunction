function zy:tune/bits
scoreboard players operation #tq zy.tmp = @s zy.tmode
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players operation #tq zy.tmp += @s zy.tsel
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players operation #tq zy.tmp += @s zy.lct
scoreboard players operation #tq zy.tmp *= #100 zy.tmp
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players set #tl zy.tmp 5
execute if score #b1 zy.tmp matches 1 run scoreboard players operation #tl zy.tmp = @s zy.tin
scoreboard players set #tr zy.tmp 5
execute if score #b2 zy.tmp matches 1 run scoreboard players operation #tr zy.tmp = @s zy.tout
scoreboard players operation #tq zy.tmp += #tl zy.tmp
scoreboard players operation #tq zy.tmp *= #10 zy.tmp
scoreboard players operation #tq zy.tmp += #tr zy.tmp
