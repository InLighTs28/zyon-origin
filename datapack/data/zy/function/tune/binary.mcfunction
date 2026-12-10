#> zy:tune/binary
#
# Canal tout-ou-rien (Perception) : 0 ou 4.
#
# Appelée par : zy:tune/out
# Scores :
#   zy.lout    brouillon du régleur : sortie du sceau affiché, avant validation.

# Canal MARCHE / ARRÊT (Perception)
execute if score #dir zy.tmp matches 1 run scoreboard players set @s zy.lout 4
execute if score #dir zy.tmp matches -1 run scoreboard players set @s zy.lout 0
