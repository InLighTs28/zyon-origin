#> zy:type/momentum/drain
#
# Applique au porteur le malus de vitesse (modificateur d'attribut zy:momentum_drain).
#
# Appelée par : zy:type/momentum/take
# Scores :
#   zy.mg      sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN.

attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_drain
scoreboard players operation @s zy.mg = #x zy.tmp
execute if score #x zy.tmp matches 0 run return 0
scoreboard players operation #v zy.tmp = #x zy.tmp
function zy:util/dec4
function zy:util/dec_neg with storage zy:m dec
function zy:type/momentum/apply_drain with storage zy:m dec
