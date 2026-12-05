scoreboard players remove @s zy.p15 1
execute if score @s zy.p15 matches ..-1 run scoreboard players set @s zy.p15 1
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
