#> zy:hud/plate_off
#
# Aucune notification : cache la plaque.
#
# Appelée par : zy:hud/plate
# Scores :
#   zy.qplt    1 quand la plaque de notification est visible.
#   zy.mprev   zy.msg déjà affiché, pour ne relancer l'animation que sur une nouvelle notification.

execute if score @s zy.qplt matches 1 run apoli:resource set @s zy:hud/plate_t 0
scoreboard players set @s zy.qplt 0
scoreboard players set @s zy.mprev 0
