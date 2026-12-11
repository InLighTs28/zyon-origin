#> zy:prog/print/near5
#
# Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de
# l'Empreinte n° 5 (zy.qx5, zy.qz5). Appelée seulement dans la même dimension.
#
# Appelée par : zy:prog/print/tr5
# Scores :
#   zy.qx5     Empreinte n° 5 (Perception) : X de la dernière trace.
#   zy.qz5     Empreinte n° 5 (Perception) : Z de la dernière trace.

# #near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de la Perception
scoreboard players operation #dx zy.tmp = #wx zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.qx5
scoreboard players operation #dz zy.tmp = #wz zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.qz5
execute if score #dx zy.tmp matches -299..299 if score #dz zy.tmp matches -299..299 run scoreboard players set #near zy.tmp 1
