#> zy:type/essence/update/arm
#
# Bonus de Transfusion du ZyoN (arm) : retire l'ancien modificateur d'attribut, mémorise la nouvelle valeur,
# puis pose le nouveau modificateur via type/essence/apply/arm (macro). Appelée seulement quand la valeur a
# changé.
#
# Appelée par : zy:type/essence/second
# Scores :
#   zy.earm    Transfusion : bonus d'armure appliqué (en points).

attribute @s minecraft:generic.armor modifier remove zy:essence_armor
scoreboard players operation @s zy.earm = #ta zy.tmp
scoreboard players operation #v zy.tmp = #ta zy.tmp
execute if score #v zy.tmp matches 0 run return 0
function zy:util/dec_signed
function zy:type/essence/apply/arm with storage zy:m dec
