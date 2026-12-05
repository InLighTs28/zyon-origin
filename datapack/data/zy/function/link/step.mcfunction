scoreboard players add #ray zy.tmp 1
execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[tag=zy.owned,tag=!zy.cur,dx=0,dy=0,dz=0,sort=nearest,limit=1] run tag @s add zy.lsel
execute if entity @e[tag=zy.lsel,limit=1] run return 1
execute unless block ~ ~ ~ #minecraft:replaceable run return 0
execute if score #ray zy.tmp < #rmax zy.tmp positioned ^ ^ ^0.5 run function zy:link/step
