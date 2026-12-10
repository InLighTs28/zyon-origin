#> zy:debug/force_apply
#
# Pose le sceau sélectionné sur l'entité, sans les vérifications habituelles.
#
# Appelée par : zy:debug/overload, zy:debug/relay_line, zy:debug/seal_dummies
# Scores :
#   zy.stack   sur une entité : nombre de sceaux qu'elle porte (4 au plus).

function zy:seal/has_it_self
execute if score #d zy.tmp matches 1 run return 0
function zy:seal/stack
execute if score @s zy.stack matches 4.. run return 0
function zy:seal/apply
