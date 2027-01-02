#> zy:prog/print/t3
#
# Retire l'Empreinte n° 3 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr3     Empreinte n° 3 (Élan) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt3     Empreinte n° 3 (Élan) : traces déjà enregistrées (3 donnent l'Empreinte).
#   zy.pc3     Empreinte n° 3 (Élan) : secondes avant qu'une nouvelle trace puisse compter.

# en tant que joueur : reprendre l'Empreinte de l'Élan (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr3 0
scoreboard players set @s zy.pt3 0
scoreboard players set @s zy.pc3 0
advancement revoke @s only zy:zyon/print_momentum
function zy:prog/count
function zy:hud/state
