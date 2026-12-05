# same request again within 5 s: not repeated
scoreboard players operation #gd zy.tmp = #gt zy.tmp
scoreboard players operation #gd zy.tmp -= @s zy.reqt
execute if score @s zy.req = #pp zy.tmp if score #gd zy.tmp matches 0..99 run return 0
scoreboard players operation @s zy.req = #pp zy.tmp
scoreboard players operation @s zy.reqt = #gt zy.tmp
scoreboard players set @s zy.ok 0
scoreboard players enable @s zy.ok
execute store result storage zy:m pact.id int 1 run scoreboard players get #pp zy.tmp
function zy:pact/ask_msg with storage zy:m pact
playsound zy:ui.open player @s ~ ~ ~ 0.6 1.4
