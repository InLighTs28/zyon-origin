#> zy:prog/print/t4
#
# Retire l'Empreinte n° 4 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr4     Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.

# en tant que joueur : reprendre l'Empreinte de l'Altération (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr4 0
advancement revoke @s only zy:zyon/print_alteration
function zy:prog/count
