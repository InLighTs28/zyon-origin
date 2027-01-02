#> zy:prog/print/t2
#
# Retire l'Empreinte n° 2 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr2     Empreinte n° 2 (Relais) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt2     Empreinte n° 2 (Relais) : traces déjà enregistrées (3 donnent l'Empreinte).
#   zy.pc2     Empreinte n° 2 (Relais) : secondes avant qu'une nouvelle trace puisse compter.

# en tant que joueur : reprendre l'Empreinte du Relais (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr2 0
scoreboard players set @s zy.pt2 0
scoreboard players set @s zy.pc2 0
advancement revoke @s only zy:zyon/print_relay
function zy:prog/count
function zy:hud/state
