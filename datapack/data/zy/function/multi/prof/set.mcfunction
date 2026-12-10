#> zy:multi/prof/set
#
# Applique #c0 … #c8 à toutes les jauges d'un porteur.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:multi/prof/apply_all, zy:seal/apply
# Scores : zy.i0, zy.i1, zy.o1, zy.i3, zy.o3, zy.i4, zy.o4, zy.o5, zy.i6 (définitions dans docs/GLOSSAIRE.md)

# en tant que porteur : chaque jauge depuis #c0..#c8
scoreboard players operation @s zy.i0 = #c0 zy.tmp
scoreboard players operation @s zy.i1 = #c1 zy.tmp
scoreboard players operation @s zy.o1 = #c2 zy.tmp
scoreboard players operation @s zy.i3 = #c3 zy.tmp
scoreboard players operation @s zy.o3 = #c4 zy.tmp
scoreboard players operation @s zy.i4 = #c5 zy.tmp
scoreboard players operation @s zy.o4 = #c6 zy.tmp
scoreboard players operation @s zy.o5 = #c7 zy.tmp
scoreboard players operation @s zy.i6 = #c8 zy.tmp
