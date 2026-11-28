scoreboard players set @s zy.con 1
function zy:rcon/defaults
playsound zy:console.open player @s ~ ~ ~ 0.6 1.1
playsound zy:alert.glitch player @s ~ ~ ~ 0.6 1
# chat panel at most once every 5 s (holding V again does not spam the chat)
execute store result score #gt zy.tmp run time query gametime
scoreboard players operation #gd zy.tmp = #gt zy.tmp
scoreboard players operation #gd zy.tmp -= @s zy.conpt
execute if score #gd zy.tmp matches ..99 run return 0
scoreboard players operation @s zy.conpt = #gt zy.tmp
function zy:panel/open
