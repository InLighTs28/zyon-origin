# ON / OFF channel (Perception)
execute if score #dir zy.tmp matches 1 run scoreboard players set @s zy.lout 4
execute if score #dir zy.tmp matches -1 run scoreboard players set @s zy.lout 0
