#> zy:link/ld
#
# Copie les canaux du sceau affiché (zy.i* / zy.o*) dans le brouillon du régleur (zy.lin / zy.lout).
#
# Appelée par : zy:link/aim, zy:tune/down, zy:tune/up
# Scores : zy.lin, zy.lout, zy.i0, zy.i1, zy.o1, zy.i3, zy.o3, zy.i4, zy.o4, zy.o5, zy.i6 (définitions dans
# docs/GLOSSAIRE.md)

# en tant que porteur visé : copie les canaux du sceau affiché (#lt) dans le brouillon du régleur zy.lin / zy.lout
scoreboard players set @s zy.lin 0
scoreboard players set @s zy.lout 0
execute if score #lt zy.tmp matches 0 run scoreboard players operation @s zy.lin = @s zy.i0
execute if score #lt zy.tmp matches 1 run scoreboard players operation @s zy.lin = @s zy.i1
execute if score #lt zy.tmp matches 1 run scoreboard players operation @s zy.lout = @s zy.o1
execute if score #lt zy.tmp matches 3 run scoreboard players operation @s zy.lin = @s zy.i3
execute if score #lt zy.tmp matches 3 run scoreboard players operation @s zy.lout = @s zy.o3
execute if score #lt zy.tmp matches 4 run scoreboard players operation @s zy.lin = @s zy.i4
execute if score #lt zy.tmp matches 4 run scoreboard players operation @s zy.lout = @s zy.o4
execute if score #lt zy.tmp matches 5 run scoreboard players operation @s zy.lout = @s zy.o5
execute if score #lt zy.tmp matches 8 run scoreboard players operation @s zy.lout = @s zy.o5
execute if score #lt zy.tmp matches 6 run scoreboard players operation @s zy.lin = @s zy.i6
