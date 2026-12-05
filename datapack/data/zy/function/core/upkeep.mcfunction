execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s1]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s2]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s3]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s4]
scoreboard players operation @s zy.cost += #c zy.tmp
# Perception: 0.1 Flux/s per bearer; staying erased costs 0.5 more (0.6 Flux/s)
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5,scores={zy.o5=1..}]
scoreboard players operation #c zy.tmp *= #k5 zy.tmp
scoreboard players operation @s zy.cost += #c zy.tmp
# Transfusion and Reveal: 0.2 Flux/s per bearer
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s6]
scoreboard players operation @s zy.cost += #c zy.tmp
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s8]
scoreboard players operation @s zy.cost += #c zy.tmp
scoreboard players operation @s zy.cost += #c zy.tmp
