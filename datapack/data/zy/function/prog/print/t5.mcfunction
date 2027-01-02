#> zy:prog/print/t5
#
# Retire l'Empreinte n° 5 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr5     Empreinte n° 5 (Perception) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt5     Empreinte n° 5 (Perception) : traces déjà enregistrées (3 donnent l'Empreinte).
#   zy.pc5     Empreinte n° 5 (Perception) : secondes avant qu'une nouvelle trace puisse compter.

# en tant que joueur : reprendre l'Empreinte de la Perception (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr5 0
scoreboard players set @s zy.pt5 0
scoreboard players set @s zy.pc5 0
advancement revoke @s only zy:zyon/print_perception
function zy:prog/count
function zy:hud/state
