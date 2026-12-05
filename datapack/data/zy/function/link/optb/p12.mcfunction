scoreboard players remove @s zy.p12 1
execute if score @s zy.p12 matches ..-1 run scoreboard players set @s zy.p12 2
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
