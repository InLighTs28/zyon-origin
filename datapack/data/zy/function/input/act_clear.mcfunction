#> zy:input/act_clear
#
# Efface l'action en attente.
#
# Appelée par : pouvoir place
# Scores :
#   zy.act     action demandée par la touche du pouvoir zy:place (1 poser, 4 accroupi = retirer…).

scoreboard players set @s zy.act 0
function zy:hud/state
