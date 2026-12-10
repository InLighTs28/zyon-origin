#> zy:prog/print/t5
#
# Retire l'Empreinte n° 5 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr5     Empreinte n° 5 (Perception) : 1 si obtenue. Elle débloque ce sceau.

# en tant que joueur : reprendre l'Empreinte de la Perception (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr5 0
advancement revoke @s only zy:zyon/print_perception
function zy:prog/count
