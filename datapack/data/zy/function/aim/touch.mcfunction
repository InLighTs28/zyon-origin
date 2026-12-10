#> zy:aim/touch
#
# Main chargée + clic droit sur une herbe, une vitre… : touche l'être juste derrière (3,5 blocs).
#
# Exécutée en tant que le ZyoN, par le pouvoir zy:touch_through.
#
# Appelée par : pouvoir touch_through
# Scores :
#   zy.rtg     1 si le toucher à travers vise bien une cible.

# en tant que ZyoN à la main chargée qui a fait un clic droit sur un bloc transparent : le premier être vivant derrière, à 3,5 blocs
tag @e[tag=zy.tgt] remove zy.tgt
scoreboard players set @s zy.rtg 0
tag @s add zy.rcs
scoreboard players set #ray zy.tmp 0
execute anchored eyes positioned ^ ^ ^0.4 run function zy:aim/touch_step
tag @s remove zy.rcs
execute if entity @e[tag=zy.tgt,limit=1] run scoreboard players set @s zy.rtg 1
