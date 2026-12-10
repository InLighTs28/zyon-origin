#> zy:core/swap_to_siphon
#
# Mémorise le sceau courant puis passe au Siphon.
#
# Appelée par : zy:core/swap
# Scores :
#   zy.last    dernier sceau choisi, pour y revenir après un échange rapide.
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.

scoreboard players operation @s zy.last = @s zy.sel
function zy:msg/select/siphon
