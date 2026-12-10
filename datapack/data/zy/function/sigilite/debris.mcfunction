#> zy:sigilite/debris
#
# Débris antiques : une Sigilite sûre, et une deuxième une fois sur deux.
#
# Appelée par : pouvoir sigilite

function zy:sigilite/drop
execute if predicate zy:chance_50 run function zy:sigilite/drop
