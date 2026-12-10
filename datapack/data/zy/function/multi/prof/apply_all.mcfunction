#> zy:multi/prof/apply_all
#
# Applique le profil actif à tous les porteurs du ZyoN.
#
# Appelée par : zy:multi/prof/use1, zy:multi/prof/use2, zy:multi/prof/use3
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.

function zy:multi/prof/init
scoreboard players operation #sp zy.tmp = @s zy.prof
function zy:multi/prof/load
scoreboard players operation #ao zy.tmp = @s zy.id
execute as @e[tag=zy.m] if score @s zy.owner = #ao zy.tmp run function zy:multi/prof/set
