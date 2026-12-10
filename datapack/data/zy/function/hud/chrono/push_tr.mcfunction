#> zy:hud/chrono/push_tr
#
# Envoie l'arc tr à sa ressource Apoli et retient la valeur envoyée.
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.qtr     valeur du chrono haut-droite déjà envoyée au HUD (cache).

scoreboard players operation @s zy.qtr = #q_tr zy.tmp
apoli:resource operation @s zy:hud/chrono_tr = #q_tr zy.tmp
