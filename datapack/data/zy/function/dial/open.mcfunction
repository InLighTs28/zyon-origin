#> zy:dial/open
#
# Ouvre la roue des sceaux (touche maintenue).
#
# Appelée par : pouvoir wheel
# Scores :
#   zy.dial    1 quand le cadran de sélection des sceaux est ouvert.

scoreboard players set @s zy.dial 1
playsound zy:ui.open player @s ~ ~ ~ 0.6 1.2
playsound zy:alert.glitch player @s ~ ~ ~ 0.5 1
function zy:hud/state
