#> zy:seal/stack
#
# Compte combien de sceaux porte cet être (zy.stack).
#
# Appelée par : zy:debug/force_apply, zy:link/bopt/t5, zy:link/bopt/t8, zy:link/read, zy:network/overload_check, zy:seal/apply, et 1 autres
# Scores :
#   zy.stack   sur une entité : nombre de sceaux qu'elle porte (4 au plus).

scoreboard players set @s zy.stack 0
execute if entity @s[tag=zy.s0] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s1] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s2] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s3] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s4] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s5] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s6] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s7] run scoreboard players add @s zy.stack 1
execute if entity @s[tag=zy.s8] run scoreboard players add @s zy.stack 1
