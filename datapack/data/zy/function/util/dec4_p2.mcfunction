#> zy:util/dec4_p2
#
# Écrit « $(w).$(f) » avec 2 zéro(s) de remplissage après la virgule. Macro.
#
# Appelée par : zy:util/dec4

$data modify storage zy:m dec.s set value "$(w).00$(f)"
