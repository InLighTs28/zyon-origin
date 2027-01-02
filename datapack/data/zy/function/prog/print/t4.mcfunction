#> zy:prog/print/t4
#
# Retire l'Empreinte n° 4 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr4     Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt4     Empreinte n° 4 (Altération) : traces déjà enregistrées (3 donnent l'Empreinte).
#   zy.pc4     Empreinte n° 4 (Altération) : secondes avant qu'une nouvelle trace puisse compter.

# en tant que joueur : reprendre l'Empreinte de l'Altération (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr4 0
scoreboard players set @s zy.pt4 0
scoreboard players set @s zy.pc4 0
advancement revoke @s only zy:zyon/print_alteration
function zy:prog/count
function zy:hud/state
