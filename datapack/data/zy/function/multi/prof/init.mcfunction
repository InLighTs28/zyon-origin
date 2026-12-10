#> zy:multi/prof/init
#
# Valeurs d'usine des 3 profils d'Émetteur, la première fois (« unless score … matches 0.. » = seulement si le
# score n'existe pas encore).
#
# Appelée par : zy:multi/prof/apply_all, zy:multi/prof/fresh, zy:multi/prof/receive, zy:multi/prof/save, zy:multi/prof/share
# Scores : zy.pf10, zy.pf11, zy.pf12, zy.pf13, zy.pf14, zy.pf15, zy.pf16, zy.pf17, zy.pf18, zy.pf20, zy.pf21,
# zy.pf22 et 15 autres (définitions dans docs/GLOSSAIRE.md)

# doses d'usine la première fois
execute unless score @s zy.pf10 matches 0.. run scoreboard players set @s zy.pf10 2
execute unless score @s zy.pf11 matches 0.. run scoreboard players set @s zy.pf11 4
execute unless score @s zy.pf12 matches 0.. run scoreboard players set @s zy.pf12 1
execute unless score @s zy.pf13 matches 0.. run scoreboard players set @s zy.pf13 0
execute unless score @s zy.pf14 matches 0.. run scoreboard players set @s zy.pf14 1
execute unless score @s zy.pf15 matches 0.. run scoreboard players set @s zy.pf15 1
execute unless score @s zy.pf16 matches 0.. run scoreboard players set @s zy.pf16 4
execute unless score @s zy.pf17 matches 0.. run scoreboard players set @s zy.pf17 0
execute unless score @s zy.pf18 matches 0.. run scoreboard players set @s zy.pf18 1
execute unless score @s zy.pf20 matches 0.. run scoreboard players set @s zy.pf20 3
execute unless score @s zy.pf21 matches 0.. run scoreboard players set @s zy.pf21 1
execute unless score @s zy.pf22 matches 0.. run scoreboard players set @s zy.pf22 4
execute unless score @s zy.pf23 matches 0.. run scoreboard players set @s zy.pf23 4
execute unless score @s zy.pf24 matches 0.. run scoreboard players set @s zy.pf24 4
execute unless score @s zy.pf25 matches 0.. run scoreboard players set @s zy.pf25 4
execute unless score @s zy.pf26 matches 0.. run scoreboard players set @s zy.pf26 4
execute unless score @s zy.pf27 matches 0.. run scoreboard players set @s zy.pf27 4
execute unless score @s zy.pf28 matches 0.. run scoreboard players set @s zy.pf28 2
execute unless score @s zy.pf30 matches 0.. run scoreboard players set @s zy.pf30 4
execute unless score @s zy.pf31 matches 0.. run scoreboard players set @s zy.pf31 2
execute unless score @s zy.pf32 matches 0.. run scoreboard players set @s zy.pf32 2
execute unless score @s zy.pf33 matches 0.. run scoreboard players set @s zy.pf33 4
execute unless score @s zy.pf34 matches 0.. run scoreboard players set @s zy.pf34 2
execute unless score @s zy.pf35 matches 0.. run scoreboard players set @s zy.pf35 2
execute unless score @s zy.pf36 matches 0.. run scoreboard players set @s zy.pf36 1
execute unless score @s zy.pf37 matches 0.. run scoreboard players set @s zy.pf37 4
execute unless score @s zy.pf38 matches 0.. run scoreboard players set @s zy.pf38 4
