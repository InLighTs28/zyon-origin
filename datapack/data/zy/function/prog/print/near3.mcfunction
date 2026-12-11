#> zy:prog/print/near3
#
# Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de
# l'Empreinte n° 3 (zy.qx3, zy.qz3). Appelée seulement dans la même dimension.
#
# Appelée par : zy:prog/print/tr3
# Scores :
#   zy.qx3     Empreinte n° 3 (Élan) : X de la dernière trace.
#   zy.qz3     Empreinte n° 3 (Élan) : Z de la dernière trace.

# #near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de l'Élan
scoreboard players operation #dx zy.tmp = #wx zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.qx3
scoreboard players operation #dz zy.tmp = #wz zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.qz3
execute if score #dx zy.tmp matches -299..299 if score #dz zy.tmp matches -299..299 run scoreboard players set #near zy.tmp 1
