scoreboard players remove @s zy.p3 1
execute if score @s zy.p3 matches ..-1 run scoreboard players set @s zy.p3 1
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
