#> zy:aim/dot_step
#
# Un pas de 0,5 bloc du rayon du point de visée (32 blocs au plus) : s'arrête sur le premier être ou le
# premier bloc plein (les blocs de #zy:see_through sont traversés) et y dessine le point.
#
# Appelée par : zy:aim/dot

scoreboard players add #dr zy.tmp 1
execute positioned ~-0.5 ~-0.5 ~-0.5 if entity @e[dx=0,dy=0,dz=0,tag=!zy.cur,type=!#zy:inert,limit=1] positioned ~0.5 ~0.5 ~0.5 run return run particle minecraft:dust{color:[0.35,0.95,1.0],scale:0.7} ~ ~ ~ 0 0 0 0 1 force @s
execute unless block ~ ~ ~ #zy:see_through positioned ^ ^ ^-0.3 run return run particle minecraft:dust{color:[0.35,0.95,1.0],scale:0.7} ~ ~ ~ 0 0 0 0 1 force @s
execute if score #dr zy.tmp matches ..63 positioned ^ ^ ^0.5 run function zy:aim/dot_step
