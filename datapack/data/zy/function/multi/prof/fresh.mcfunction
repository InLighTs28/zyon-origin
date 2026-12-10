#> zy:multi/prof/fresh
#
# Applique le profil actif à un sceau qui vient d'être posé.
#
# Appelée par : zy:seal/apply
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).

function zy:multi/prof/init
scoreboard players operation #sp zy.tmp = @s zy.prof
function zy:multi/prof/load
