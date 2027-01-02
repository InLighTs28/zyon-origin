#> zy:util/pos
#
# Copie la position d'un repère invisible posé sur un joueur, puis le retire : bien moins cher que lire le NBT
# du joueur, très lourd dans un gros modpack.
#
# Exécutée en tant que le repère (marker)
#
# Appelée par : zy:multi/react/tp, zy:prog/pearl_check, zy:prog/pearl_start, zy:ring/seat

data modify storage zy:m pos set from entity @s Pos
kill @s
