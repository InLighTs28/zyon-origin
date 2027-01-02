#> zy:seal/unkeep
#
# Rend au porteur sa disparition naturelle quand le sceau est retiré.
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/clear

data modify entity @s PersistenceRequired set value 0b
tag @s remove zy.keep
