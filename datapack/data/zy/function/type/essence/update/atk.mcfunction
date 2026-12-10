#> zy:type/essence/update/atk
#
# Bonus de Transfusion du ZyoN (atk) : retire l'ancien modificateur d'attribut, mémorise la nouvelle valeur,
# puis pose le nouveau modificateur via type/essence/apply/atk (macro). Appelée seulement quand la valeur a
# changé.
#
# Appelée par : zy:type/essence/second
# Scores :
#   zy.eatk    Transfusion : bonus d'attaque appliqué.

attribute @s minecraft:generic.attack_damage modifier remove zy:essence_strength
scoreboard players operation @s zy.eatk = #tt zy.tmp
scoreboard players operation #v zy.tmp = #tt zy.tmp
execute if score #v zy.tmp matches 0 run return 0
function zy:util/dec_signed
function zy:type/essence/apply/atk with storage zy:m dec
