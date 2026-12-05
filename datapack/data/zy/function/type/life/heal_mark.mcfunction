# tenths of HP to give back, as tags read by the power zy:lifeheal (Apoli heal works on players too)
scoreboard players operation #h zy.tmp = #tot zy.tmp
execute if score #h zy.tmp matches 256.. run scoreboard players set #h zy.tmp 255
execute if score #h zy.tmp matches 128.. run tag @s add zy.hb128
execute if score #h zy.tmp matches 128.. run scoreboard players remove #h zy.tmp 128
execute if score #h zy.tmp matches 64.. run tag @s add zy.hb64
execute if score #h zy.tmp matches 64.. run scoreboard players remove #h zy.tmp 64
execute if score #h zy.tmp matches 32.. run tag @s add zy.hb32
execute if score #h zy.tmp matches 32.. run scoreboard players remove #h zy.tmp 32
execute if score #h zy.tmp matches 16.. run tag @s add zy.hb16
execute if score #h zy.tmp matches 16.. run scoreboard players remove #h zy.tmp 16
execute if score #h zy.tmp matches 8.. run tag @s add zy.hb8
execute if score #h zy.tmp matches 8.. run scoreboard players remove #h zy.tmp 8
execute if score #h zy.tmp matches 4.. run tag @s add zy.hb4
execute if score #h zy.tmp matches 4.. run scoreboard players remove #h zy.tmp 4
execute if score #h zy.tmp matches 2.. run tag @s add zy.hb2
execute if score #h zy.tmp matches 2.. run scoreboard players remove #h zy.tmp 2
execute if score #h zy.tmp matches 1.. run tag @s add zy.hb1
execute if score #h zy.tmp matches 1.. run scoreboard players remove #h zy.tmp 1
scoreboard players set @a[tag=zy.cur,limit=1] zy.lheal 1
