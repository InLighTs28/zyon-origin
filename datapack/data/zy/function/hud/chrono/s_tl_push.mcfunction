execute if score #tm zy.tmp matches 0 if score @s zy.qtla matches 1 run apoli:resource set @s zy:hud/chrono_tl_a 0
execute if score #tm zy.tmp matches 0 run return run scoreboard players set @s zy.qtla 0
scoreboard players operation #te zy.tmp = #gt zy.tmp
scoreboard players operation #te zy.tmp += #tr zy.tmp
scoreboard players operation #td zy.tmp = #te zy.tmp
scoreboard players operation #td zy.tmp -= @s zy.qtle
execute if score @s zy.qtla matches 1 if score #tm zy.tmp = @s zy.qtlm if score #td zy.tmp matches -1..1 run return 0
scoreboard players set @s zy.qtla 1
scoreboard players operation @s zy.qtlm = #tm zy.tmp
scoreboard players operation @s zy.qtle = #te zy.tmp
apoli:resource operation @s zy:hud/chrono_tl_m = #tm zy.tmp
apoli:resource operation @s zy:hud/chrono_tl_e = #te zy.tmp
apoli:resource operation @s zy:hud/chrono_tl_l = #tl zy.tmp
apoli:resource set @s zy:hud/chrono_tl_a 1
