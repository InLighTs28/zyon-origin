scoreboard players operation @s zy.nlast = @s zy.note
scoreboard players set @s zy.nage 0
scoreboard players set #pw zy.tmp 0
function zy:hud/plate_lookup
scoreboard players operation @s zy.qplw = #pw zy.tmp
apoli:resource operation @s zy:hud/plate_w = #pw zy.tmp
