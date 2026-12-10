#> zy:input/p_hold
#
# Touche maintenue, à chaque tick : 0,5 s arme la rupture, 1,5 s arme la dissolution, 10 s annule.
#
# Appelée par : zy:core/tick
# Scores :
#   zy.hold    ticks pendant lesquels la touche est maintenue.

scoreboard players add @s zy.hold 1
execute if score @s zy.hold matches 10 run function zy:input/p_armed_shatter
execute if score @s zy.hold matches 30 run function zy:input/p_armed_dissolve
execute if score @s zy.hold matches 200.. run function zy:input/p_reset
function zy:hud/state
