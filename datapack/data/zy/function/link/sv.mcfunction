#> zy:link/sv
#
# Réécrit le brouillon du régleur dans les canaux du sceau affiché. Le couple ld / sv permet d'écrire un seul
# code de réglage pour huit sceaux qui ont chacun leurs propres scores.
#
# Appelée par : zy:tune/down, zy:tune/reset, zy:tune/up
# Scores : zy.i0, zy.lin, zy.i1, zy.o1, zy.lout, zy.i3, zy.o3, zy.i4, zy.o4, zy.o5, zy.i6 (définitions dans
# docs/GLOSSAIRE.md)

# en tant que porteur visé : réécrit le brouillon du régleur dans le sceau affiché (#lt)
execute if score #lt zy.tmp matches 0 run scoreboard players operation @s zy.i0 = @s zy.lin
execute if score #lt zy.tmp matches 1 run scoreboard players operation @s zy.i1 = @s zy.lin
execute if score #lt zy.tmp matches 1 run scoreboard players operation @s zy.o1 = @s zy.lout
execute if score #lt zy.tmp matches 3 run scoreboard players operation @s zy.i3 = @s zy.lin
execute if score #lt zy.tmp matches 3 run scoreboard players operation @s zy.o3 = @s zy.lout
execute if score #lt zy.tmp matches 4 run scoreboard players operation @s zy.i4 = @s zy.lin
execute if score #lt zy.tmp matches 4 run scoreboard players operation @s zy.o4 = @s zy.lout
execute if score #lt zy.tmp matches 5 run scoreboard players operation @s zy.o5 = @s zy.lout
execute if score #lt zy.tmp matches 8 run scoreboard players operation @s zy.o5 = @s zy.lout
execute if score #lt zy.tmp matches 6 run scoreboard players operation @s zy.i6 = @s zy.lin
