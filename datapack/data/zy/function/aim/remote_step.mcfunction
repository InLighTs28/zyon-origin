#> zy:aim/remote_step
#
# Un pas du rayon de Contact à distance (0,25 bloc). S'arrête sur un être vivant, sur un bloc opaque, ou après
# 24 pas. Technique classique du rayon récursif en mcfunction : chaque appel avance avec « positioned ^ ^
# ^0.25 » puis se rappelle lui-même.
#
# Appelée par : zy:aim/remote

scoreboard players add #ray zy.tmp 1
execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[dx=0,dy=0,dz=0,tag=!zy.rcs,type=!#zy:inert,sort=nearest,limit=1] if data entity @s Health unless entity @s[gamemode=spectator] run tag @s add zy.tgt
execute if entity @e[tag=zy.tgt,limit=1] run return 1
execute unless block ~ ~ ~ #zy:see_through run return 0
execute if score #ray zy.tmp matches ..23 positioned ^ ^ ^0.25 run function zy:aim/remote_step
