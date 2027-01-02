#> zy:seal/keep
#
# Empêche un porteur de disparaître naturellement tant qu'il est scellé (tag zy.keep).
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/new

data modify entity @s PersistenceRequired set value 1b
tag @s add zy.keep
