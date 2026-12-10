#> zy:multi/prof/load
#
# Charge le profil n° #sp dans les variables #c0 … #c8 (une par jauge).
#
# Appelée par : zy:multi/prof/apply_all, zy:multi/prof/fresh, zy:multi/prof/save, zy:multi/prof/share
# Scores : zy.pf10, zy.pf11, zy.pf12, zy.pf13, zy.pf14, zy.pf15, zy.pf16, zy.pf17, zy.pf18, zy.pf20, zy.pf21,
# zy.pf22 et 15 autres (définitions dans docs/GLOSSAIRE.md)

# #sp = emplacement -> #c0..#c8
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c0 zy.tmp = @s zy.pf10
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c1 zy.tmp = @s zy.pf11
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c2 zy.tmp = @s zy.pf12
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c3 zy.tmp = @s zy.pf13
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c4 zy.tmp = @s zy.pf14
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c5 zy.tmp = @s zy.pf15
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c6 zy.tmp = @s zy.pf16
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c7 zy.tmp = @s zy.pf17
execute if score #sp zy.tmp matches 1 run scoreboard players operation #c8 zy.tmp = @s zy.pf18
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c0 zy.tmp = @s zy.pf20
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c1 zy.tmp = @s zy.pf21
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c2 zy.tmp = @s zy.pf22
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c3 zy.tmp = @s zy.pf23
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c4 zy.tmp = @s zy.pf24
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c5 zy.tmp = @s zy.pf25
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c6 zy.tmp = @s zy.pf26
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c7 zy.tmp = @s zy.pf27
execute if score #sp zy.tmp matches 2 run scoreboard players operation #c8 zy.tmp = @s zy.pf28
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c0 zy.tmp = @s zy.pf30
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c1 zy.tmp = @s zy.pf31
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c2 zy.tmp = @s zy.pf32
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c3 zy.tmp = @s zy.pf33
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c4 zy.tmp = @s zy.pf34
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c5 zy.tmp = @s zy.pf35
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c6 zy.tmp = @s zy.pf36
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c7 zy.tmp = @s zy.pf37
execute if score #sp zy.tmp matches 3 run scoreboard players operation #c8 zy.tmp = @s zy.pf38
