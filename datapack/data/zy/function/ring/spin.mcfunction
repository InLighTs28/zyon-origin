#> zy:ring/spin
#
# Fait tourner l'anneau d'un quart de tour par seconde, dans un sens ou l'autre selon la couche. La rotation
# est interpolée par le client (interpolation_duration 20) : un seul ordre par seconde suffit pour une
# animation fluide.
#
# Exécutée en tant que chaque anneau, une fois par seconde.
#
# Appelée par : zy:global_second
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
#   zy.spin    sur un anneau : angle de rotation, avancé chaque seconde.
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).

execute if entity @s[tag=zy.dying] run return 0
scoreboard players operation #u zy.tmp = @s zy.uid
execute as @e[tag=zy.dormant] if score @s zy.uid = #u zy.tmp run return run scoreboard players set #u zy.tmp -1
execute if score #u zy.tmp matches -1 run return 0
scoreboard players add @s zy.spin 1
execute if score @s zy.spin matches 4.. run scoreboard players set @s zy.spin 0
scoreboard players operation #par zy.tmp = @s zy.layer
scoreboard players set #k zy.tmp 2
scoreboard players operation #par zy.tmp %= #k zy.tmp
execute if score @s zy.spin matches 0 if score #par zy.tmp matches 1 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0.70711f,0f,0.70711f]}}
execute if score @s zy.spin matches 0 if score #par zy.tmp matches 0 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,-0.70711f,0f,0.70711f]}}
execute if score @s zy.spin matches 1 if score #par zy.tmp matches 1 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,1.0f,0f,0.0f]}}
execute if score @s zy.spin matches 1 if score #par zy.tmp matches 0 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,-1.0f,0f,0.0f]}}
execute if score @s zy.spin matches 2 if score #par zy.tmp matches 1 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0.70711f,0f,-0.70711f]}}
execute if score @s zy.spin matches 2 if score #par zy.tmp matches 0 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,-0.70711f,0f,-0.70711f]}}
execute if score @s zy.spin matches 3 if score #par zy.tmp matches 1 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,0.0f,0f,-1.0f]}}
execute if score @s zy.spin matches 3 if score #par zy.tmp matches 0 run data merge entity @s {start_interpolation:0,interpolation_duration:20,transformation:{left_rotation:[0f,-0.0f,0f,-1.0f]}}
