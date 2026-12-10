#> zy:prog/print/t6
#
# Retire l'Empreinte n° 6 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.

# en tant que joueur : reprendre l'Empreinte de la Transfusion (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr6 0
advancement revoke @s only zy:zyon/print_transfusion
function zy:prog/count
