#> zy:multi/prof/grab
#
# Lit les jauges du dernier porteur réglé dans #c0 … #c8.
#
# Exécutée en tant que ce porteur.
#
# Appelée par : zy:multi/prof/save
# Scores : zy.i0, zy.i1, zy.o1, zy.i3, zy.o3, zy.i4, zy.o4, zy.o5, zy.i6 (définitions dans docs/GLOSSAIRE.md)

# en tant que dernier porteur réglé : les jauges des sceaux qu'il porte -> #c*
execute if entity @s[tag=zy.s0] run scoreboard players operation #c0 zy.tmp = @s zy.i0
execute if entity @s[tag=zy.s1] run scoreboard players operation #c1 zy.tmp = @s zy.i1
execute if entity @s[tag=zy.s1] run scoreboard players operation #c2 zy.tmp = @s zy.o1
execute if entity @s[tag=zy.s3] run scoreboard players operation #c3 zy.tmp = @s zy.i3
execute if entity @s[tag=zy.s3] run scoreboard players operation #c4 zy.tmp = @s zy.o3
execute if entity @s[tag=zy.s4] run scoreboard players operation #c5 zy.tmp = @s zy.i4
execute if entity @s[tag=zy.s4] run scoreboard players operation #c6 zy.tmp = @s zy.o4
execute if entity @s[tag=zy.s5] run scoreboard players operation #c7 zy.tmp = @s zy.o5
execute if entity @s[tag=zy.s8] run scoreboard players operation #c7 zy.tmp = @s zy.o5
execute if entity @s[tag=zy.s6] run scoreboard players operation #c8 zy.tmp = @s zy.i6
