#> zy:link/step
#
# Un pas du rayon du régleur (0,5 bloc) : s'arrête sur le premier porteur (tag zy.tun) ou sur un bloc opaque ;
# les blocs de #zy:see_through sont traversés.
#
# Appelée par : zy:link/aim

scoreboard players add #ray zy.tmp 1
execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[tag=zy.tun,tag=!zy.cur,dx=0,dy=0,dz=0,sort=nearest,limit=1] run tag @s add zy.lsel
execute if entity @e[tag=zy.lsel,limit=1] run return 1
execute unless block ~ ~ ~ #zy:see_through run return 0
execute if score #ray zy.tmp < #rmax zy.tmp positioned ^ ^ ^0.5 run function zy:link/step
