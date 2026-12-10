#> zy:util/dec_pad
#
# Écrit « $(w).0$(f) » (partie décimale sur un seul chiffre). Macro.
#
# Appelée par : zy:util/dec

$data modify storage zy:m dec.s set value "$(w).0$(f)"
