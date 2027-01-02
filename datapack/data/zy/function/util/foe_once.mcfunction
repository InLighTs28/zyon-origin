#> zy:util/foe_once
#
# Comme util/foe, mais une seule fois par être (tag zy.fok), pour les vérifications répétées.
#
# Exécutée en tant que l'être à juger
#
# Appelée par : zy:core/signature, zy:type/momentum/drift

execute if entity @s[tag=zy.fok] run return 0
tag @s add zy.fok
function zy:util/foe
