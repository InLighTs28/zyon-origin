#> zy:util/dec_neg
#
# Ajoute le signe moins devant le texte. Macro.
#
# Appelée par : zy:type/momentum/drain, zy:util/dec_signed

$data modify storage zy:m dec.s set value "-$(s)"
