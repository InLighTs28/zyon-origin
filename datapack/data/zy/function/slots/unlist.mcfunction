#> zy:slots/unlist
#
# Retire un nom de la liste zy:slots names. Macro : $(n).
#
# Appelée par : zy:slots/release, zy:slots/take

$data remove storage zy:slots names[{n:"$(n)"}]
