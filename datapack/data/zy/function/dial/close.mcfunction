#> zy:dial/close
#
# Ferme la roue et charge la main avec le sceau choisi s'il est déverrouillé.
#
# Appelée par : pouvoir wheel
# Scores :
#   zy.dial    1 quand le cadran de sélection des sceaux est ouvert.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.

scoreboard players set @s zy.dial 0
function zy:core/stats
function zy:seal/required
execute if score @s zy.tier >= #req zy.tmp run function zy:input/charge_seal
function zy:hud/state
