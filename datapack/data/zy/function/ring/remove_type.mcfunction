#> zy:ring/remove_type
#
# Retire l'anneau d'un type de sceau précis et resserre les couches restantes.
#
# Appelée par : zy:link/bopt/t5, zy:link/bopt/t8
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
#   zy.stype   sur un sceau : son type (même numérotation que zy.sel).
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).

scoreboard players operation #u zy.tmp = @s zy.uid
scoreboard players set #lay zy.tmp 0
execute as @e[type=item_display,tag=zy.ring,tag=!zy.dying] if score @s zy.uid = #u zy.tmp if score @s zy.stype = #type zy.tmp store result score #lay zy.tmp run scoreboard players get @s zy.layer
execute as @e[type=item_display,tag=zy.ring,tag=!zy.dying] if score @s zy.uid = #u zy.tmp if score @s zy.stype = #type zy.tmp run function zy:ring/burst
execute as @e[type=item_display,tag=zy.ring,tag=!zy.dying] if score @s zy.uid = #u zy.tmp if score @s zy.layer > #lay zy.tmp run function zy:ring/shift_in
