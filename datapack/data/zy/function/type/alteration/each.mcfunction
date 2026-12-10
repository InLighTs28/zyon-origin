#> zy:type/alteration/each
#
# Parcourt la liste zy:alt fx élément par élément : prend le premier, le retire, le traite, se rappelle. C'est
# la façon standard d'itérer sur une liste NBT en mcfunction.
#
# Appelée par : zy:type/alteration/source

# Boucle sur une liste NBT : on lit le premier élément (fx[0]), on le retire, on le traite, puis la fonction
# s'appelle elle-même. Le « return 0 » du haut arrête la récursion quand la liste est vide.
execute unless data storage zy:alt fx[0] run return 0
data modify storage zy:alt e set from storage zy:alt fx[0]
data remove storage zy:alt fx[0]
execute unless data storage zy:alt e{show_particles:0b} run function zy:type/alteration/pick
function zy:type/alteration/each
