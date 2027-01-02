#> zy:aim/step
#
# Un pas du rayon de rupture (0,5 bloc, 96 pas au plus) ; ne retient que les sceaux du ZyoN (#ao).
#
# Appelée par : zy:aim/shatter
# Scores :
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.

scoreboard players add #ray zy.tmp 1
execute positioned ~-0.5 ~-0.5 ~-0.5 as @e[tag=zy.m,dx=0,dy=0,dz=0,sort=nearest] if score @s zy.owner = #ao zy.tmp run tag @s add zy.tgt
execute if entity @e[tag=zy.tgt,limit=1] run return 1
execute unless block ~ ~ ~ #zy:see_through run return 0
execute if score #ray zy.tmp matches ..191 positioned ^ ^ ^0.5 run function zy:aim/step
