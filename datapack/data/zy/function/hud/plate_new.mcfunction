scoreboard players operation @s zy.nlast = @s zy.note
scoreboard players set #pw zy.tmp 0
function zy:hud/plate_lookup
execute if score #pw zy.tmp matches 0 run return run function zy:hud/plate_off
execute store result score #ps zy.tmp run time query gametime
scoreboard players operation #ps zy.tmp %= #1m zy.tmp
scoreboard players operation #pe zy.tmp = #ps zy.tmp
scoreboard players operation #pe zy.tmp += @s zy.msg
apoli:resource operation @s zy:hud/plate_w = #pw zy.tmp
apoli:resource operation @s zy:hud/plate_s = #ps zy.tmp
apoli:resource operation @s zy:hud/plate_e = #pe zy.tmp
apoli:resource set @s zy:hud/plate_a 1
scoreboard players set @s zy.qplt 1
