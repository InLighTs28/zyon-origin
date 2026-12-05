# as a receiver: seconds = ticks x IN/4 x OUT/4 / 20
scoreboard players set #lo zy.tmp 4
execute if score #rel zy.tmp matches 0 run scoreboard players operation #lo zy.tmp = @s zy.o4
scoreboard players operation #t zy.tmp = #dt zy.tmp
scoreboard players operation #t zy.tmp *= #lo zy.tmp
scoreboard players operation #t zy.tmp /= #80 zy.tmp
scoreboard players operation #t zy.tmp /= #k4 zy.tmp
execute if score #t zy.tmp matches ..0 run return 0
execute store result storage zy:alt a.sec int 1 run scoreboard players get #t zy.tmp
function zy:type/alteration/apply with storage zy:alt a
