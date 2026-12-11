#> zy:prog/print/near4
#
# Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de
# l'Empreinte n° 4 (zy.qx4, zy.qz4). Appelée seulement dans la même dimension.
#
# Appelée par : zy:prog/print/tr4
# Scores :
#   zy.qx4     Empreinte n° 4 (Altération) : X de la dernière trace.
#   zy.qz4     Empreinte n° 4 (Altération) : Z de la dernière trace.

# #near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de l'Altération
scoreboard players operation #dx zy.tmp = #wx zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.qx4
scoreboard players operation #dz zy.tmp = #wz zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.qz4
execute if score #dx zy.tmp matches -299..299 if score #dz zy.tmp matches -299..299 run scoreboard players set #near zy.tmp 1
