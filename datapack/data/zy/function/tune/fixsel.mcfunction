# keep the selected gauge on one this seal has (1 IN, 2 OUT, 3 OPTION)
function zy:tune/bits
execute unless score @s zy.tsel matches 1..3 run scoreboard players set @s zy.tsel 1
execute if score @s zy.tsel matches 1 if score #b1 zy.tmp matches 0 run scoreboard players set @s zy.tsel 2
execute if score @s zy.tsel matches 2 if score #b2 zy.tmp matches 0 run scoreboard players set @s zy.tsel 3
execute if score @s zy.tsel matches 3 if score #b4 zy.tmp matches 0 run scoreboard players set @s zy.tsel 1
execute if score @s zy.tsel matches 1 if score #b1 zy.tmp matches 0 run scoreboard players set @s zy.tsel 2
execute if score @s zy.tsel matches 2 if score #b2 zy.tmp matches 0 run scoreboard players set @s zy.tsel 3
execute if score @s zy.tsel matches 3 if score #b4 zy.tmp matches 0 run scoreboard players set @s zy.tsel 1
