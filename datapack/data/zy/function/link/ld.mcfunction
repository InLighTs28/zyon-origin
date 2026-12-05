# as the bearer in sight: copy the channels of the seal shown (#lt) into the tuner's scratch zy.lin / zy.lout
scoreboard players set @s zy.lin 0
scoreboard players set @s zy.lout 0
execute if score #lt zy.tmp matches 0 run scoreboard players operation @s zy.lin = @s zy.i0
execute if score #lt zy.tmp matches 1 run scoreboard players operation @s zy.lin = @s zy.i1
execute if score #lt zy.tmp matches 1 run scoreboard players operation @s zy.lout = @s zy.o1
execute if score #lt zy.tmp matches 3 run scoreboard players operation @s zy.lin = @s zy.i3
execute if score #lt zy.tmp matches 3 run scoreboard players operation @s zy.lout = @s zy.o3
execute if score #lt zy.tmp matches 4 run scoreboard players operation @s zy.lin = @s zy.i4
execute if score #lt zy.tmp matches 4 run scoreboard players operation @s zy.lout = @s zy.o4
execute if score #lt zy.tmp matches 5 run scoreboard players operation @s zy.lout = @s zy.o5
execute if score #lt zy.tmp matches 8 run scoreboard players operation @s zy.lout = @s zy.o5
execute if score #lt zy.tmp matches 6 run scoreboard players operation @s zy.lin = @s zy.i6
