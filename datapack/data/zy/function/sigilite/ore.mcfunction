#> zy:sigilite/ore
#
# Minerai de deepslate ou bloc d'améthyste cassé par un ZyoN : 8 % de chance de Sigilite.
#
# Exécutée à la position du bloc cassé, par le pouvoir zy:sigilite.
#
# Appelée par : pouvoir sigilite

# minerais de deepslate et amas d'améthyste cassés par un ZyoN (contexte : position du bloc)
execute if predicate zy:chance_8 run function zy:sigilite/drop
