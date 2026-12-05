# % of its speed this bearer really gives you
execute store result score #x zy.tmp run attribute @s minecraft:generic.movement_speed get 10000
scoreboard players operation #x zy.tmp += @s zy.mg
scoreboard players operation #v1 zy.tmp = @s zy.mg
scoreboard players operation #v1 zy.tmp *= #100 zy.tmp
execute if score #x zy.tmp matches 1.. run scoreboard players operation #v1 zy.tmp /= #x zy.tmp
execute if score #x zy.tmp matches ..0 run scoreboard players set #v1 zy.tmp 0
