#> zy:prog/print/t7
#
# Retire l'Empreinte n° 7 (commande d'admin) ; les sceaux déjà posés restent jusqu'à leur fin.
#
# Appelée par : zy:prog/print/take
# Scores :
#   zy.pr7     Empreinte n° 7 (Ancre) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt7     Empreinte n° 7 (Ancre) : traces déjà enregistrées (3 donnent l'Empreinte).
#   zy.pc7     Empreinte n° 7 (Ancre) : secondes avant qu'une nouvelle trace puisse compter.

# en tant que joueur : reprendre l'Empreinte de l'Ancre (admin) ; les sceaux déjà posés restent jusqu'à leur fin
scoreboard players set @s zy.pr7 0
scoreboard players set @s zy.pt7 0
scoreboard players set @s zy.pc7 0
advancement revoke @s only zy:zyon/print_anchor
function zy:prog/count
function zy:hud/state
