#> zy:multi/prof/cycle
#
# Émetteur en main, rien de visé, clic droit : profil suivant.
#
# Appelée par : zy:tune/click
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).

# Émetteur en main principale, visant le vide, clic droit : profil suivant
execute if score @s zy.prof matches 3.. run return run function zy:multi/prof/use1
execute if score @s zy.prof matches 2 run return run function zy:multi/prof/use3
execute if score @s zy.prof matches 1 run return run function zy:multi/prof/use2
function zy:multi/prof/use1
