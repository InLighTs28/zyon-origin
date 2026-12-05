# as the ZyoN, every second. Transfusion is zero-sum: what one being gains, another loses.
# #ta / #tt / #th = what you gain (hundredths of armor / attack / max health; negative when you give).
attribute @s minecraft:generic.movement_speed modifier remove zy:essence_speed
execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur]
execute if score #n zy.tmp matches 0 if score @s zy.esskeep matches ..0 run return run function zy:type/essence/clean
execute if score #n zy.tmp matches 0 run return 0
scoreboard players set #ta zy.tmp 0
scoreboard players set #tt zy.tmp 0
scoreboard players set #th zy.tmp 0
execute if entity @s[tag=zy.s6] run function zy:type/essence/support
execute unless entity @s[tag=zy.s6] run function zy:type/essence/drain
execute unless score #ta zy.tmp = @s zy.earm run function zy:type/essence/update/arm
execute unless score #tt zy.tmp = @s zy.eatk run function zy:type/essence/update/atk
execute unless score #th zy.tmp = @s zy.ehp run function zy:type/essence/update/hp
execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:fireproof] run effect give @s minecraft:fire_resistance 2 0 true
execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:aquatic] run effect give @s minecraft:water_breathing 2 0 true
execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:aquatic] run effect give @s minecraft:dolphins_grace 2 0 true
execute if score @s zy.tier matches 7.. if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:flying] unless predicate zy:sneaking run effect give @s minecraft:slow_falling 2 0 true
