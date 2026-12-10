#> zy:util/dec4_p0
#
# Écrit « $(w).$(f) » avec 0 zéro(s) de remplissage après la virgule. Macro.
#
# Appelée par : zy:util/dec4

$data modify storage zy:m dec.s set value "$(w).$(f)"
