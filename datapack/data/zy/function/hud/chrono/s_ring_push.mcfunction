execute if score #tm zy.tmp matches 0 if score @s zy.qringa matches 1 run apoli:resource set @s zy:hud/chrono_ring_a 0
execute if score #tm zy.tmp matches 0 run return run scoreboard players set @s zy.qringa 0
scoreboard players operation #te zy.tmp = #gt zy.tmp
scoreboard players operation #te zy.tmp += #tr zy.tmp
scoreboard players operation #td zy.tmp = #te zy.tmp
scoreboard players operation #td zy.tmp -= @s zy.qringe
execute if score @s zy.qringa matches 1 if score #tm zy.tmp = @s zy.qringm if score #td zy.tmp matches -1..1 run return 0
scoreboard players set @s zy.qringa 1
scoreboard players operation @s zy.qringm = #tm zy.tmp
scoreboard players operation @s zy.qringe = #te zy.tmp
apoli:resource operation @s zy:hud/chrono_ring_m = #tm zy.tmp
apoli:resource operation @s zy:hud/chrono_ring_e = #te zy.tmp
apoli:resource operation @s zy:hud/chrono_ring_l = #tl zy.tmp
apoli:resource set @s zy:hud/chrono_ring_a 1
