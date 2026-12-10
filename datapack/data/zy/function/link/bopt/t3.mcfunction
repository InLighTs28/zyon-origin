#> zy:link/bopt/t3
#
# Option de l'Élan pour CE porteur : attirer, repousser ou laisse.
#
# Exécutée en tant que le porteur visé.
#
# Appelée par : zy:link/opt_do, zy:tune/opt
# Scores :
#   zy.mm      sur un porteur d'Élan : mode choisi au régleur (0 à 2).

# Mode d'Élan de ce porteur : 0 tirer, 1 pousser, 2 laisse
scoreboard players operation @s zy.mm += #dir zy.tmp
execute if score @s zy.mm matches 3.. run scoreboard players set @s zy.mm 0
execute if score @s zy.mm matches ..-1 run scoreboard players set @s zy.mm 2
particle minecraft:cloud ~ ~0.3 ~ 0.3 0.1 0.3 0.02 8 normal
playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.6 1.5
