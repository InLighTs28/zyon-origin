# sci-fi plate behind top-centre notifications · client-timed (start/end sent once)
execute unless score @s zy.msg matches 1.. run return run function zy:hud/plate_off
execute if score @s zy.con matches 1.. run return run function zy:hud/plate_off
execute unless score @s zy.note = @s zy.nlast run function zy:hud/plate_new
execute if score @s zy.msg > @s zy.mprev run function zy:hud/plate_new
scoreboard players operation @s zy.mprev = @s zy.msg
