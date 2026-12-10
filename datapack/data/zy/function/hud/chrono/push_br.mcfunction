#> zy:hud/chrono/push_br
#
# Envoie l'arc br à sa ressource Apoli et retient la valeur envoyée.
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.qbr     valeur du chrono bas-droite déjà envoyée au HUD (cache).

scoreboard players operation @s zy.qbr = #q_br zy.tmp
apoli:resource operation @s zy:hud/chrono_br = #q_br zy.tmp
