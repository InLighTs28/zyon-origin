#> zy:aim/touch_step
#
# Un pas du rayon de toucher à travers (0,25 bloc, 14 pas au plus).
#
# Appelée par : zy:aim/touch

scoreboard players add #ray zy.tmp 1
execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[dx=0,dy=0,dz=0,tag=!zy.rcs,type=!#zy:inert,sort=nearest,limit=1] if data entity @s Health unless entity @s[gamemode=spectator] run tag @s add zy.tgt
execute if entity @e[tag=zy.tgt,limit=1] run return 1
execute unless block ~ ~ ~ #zy:see_through run return 0
execute if score #ray zy.tmp matches ..13 positioned ^ ^ ^0.25 run function zy:aim/touch_step
