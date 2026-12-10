#> zy:debug/sidebar
#
# Affiche ou cache le tableau latéral de débogage.
#
# Appelée par : zy:debug/help
# Scores :
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

execute if entity @s[tag=zy.debug] run return run function zy:debug/sidebar_off
tag @s add zy.debug
scoreboard objectives setdisplay sidebar zy.dbg
