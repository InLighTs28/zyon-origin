#> zy:prog/print/t6
#
# Retire l'Empreinte n° 6 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt6     Empreinte n° 6 (Transfusion) : traces déjà enregistrées (3 donnent l'Empreinte).
#   zy.pc6     Empreinte n° 6 (Transfusion) : secondes avant qu'une nouvelle trace puisse compter.

# en tant que joueur : reprendre l'Empreinte de la Transfusion (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr6 0
scoreboard players set @s zy.pt6 0
scoreboard players set @s zy.pc6 0
advancement revoke @s only zy:zyon/print_transfusion
function zy:prog/count
function zy:hud/state
