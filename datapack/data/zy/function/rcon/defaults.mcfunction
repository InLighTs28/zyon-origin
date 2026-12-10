#> zy:rcon/defaults
#
# Remet dans leurs bornes les options du réseau (zy.p*) : une valeur absente ou hors limites prend sa valeur
# par défaut. Motif « unless score … matches 0..2 run set » = valider une entrée.
#
# Appelée par : zy:core/second, zy:origin/added, zy:origin/fresh
# Scores : zy.p3, zy.p6, zy.p12, zy.p15, zy.p16, zy.p0, zy.p2, zy.p5, zy.p7, zy.p13, zy.p14 (définitions dans
# docs/GLOSSAIRE.md)

# options encore réglées par le joueur (V + touche principale sur un porteur)
execute unless score @s zy.p3 matches 0..1 run scoreboard players set @s zy.p3 0
execute unless score @s zy.p6 matches 0..2 run scoreboard players set @s zy.p6 0
execute unless score @s zy.p12 matches 0..2 run scoreboard players set @s zy.p12 2
execute unless score @s zy.p15 matches 0..1 run scoreboard players set @s zy.p15 1
execute unless score @s zy.p16 matches 0..1 run scoreboard players set @s zy.p16 0
# corrigé depuis la beta.3 (les modes de lien les remplacent)
scoreboard players set @s zy.p0 4
scoreboard players set @s zy.p2 4
scoreboard players set @s zy.p5 1
scoreboard players set @s zy.p7 1
scoreboard players set @s zy.p13 0
scoreboard players set @s zy.p14 0
