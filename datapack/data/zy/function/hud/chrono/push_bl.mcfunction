#> zy:hud/chrono/push_bl
#
# Envoie l'arc bl à sa ressource Apoli et retient la valeur envoyée.
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.qbl     valeur du chrono bas-gauche déjà envoyée au HUD (cache).

scoreboard players operation @s zy.qbl = #q_bl zy.tmp
apoli:resource operation @s zy:hud/chrono_bl = #q_bl zy.tmp
