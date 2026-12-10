#> zy:link/opt
#
# Touche V + touche principale, ou jauge OPTION : change l'option du sceau visé (ou le verrou de surcharge si
# rien n'est visé).
#
# Appelée par : zy:tune/opt

# V + touche principale, ou la jauge OPTION : option du sceau visé (verrou de surcharge du réseau quand rien n'est visé)
execute if entity @s[tag=zy.cur] run return run function zy:link/opt_do
scoreboard players set #dir zy.tmp 1
tag @s add zy.cur
function zy:link/opt_do
tag @s remove zy.cur
