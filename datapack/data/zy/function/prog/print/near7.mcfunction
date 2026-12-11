#> zy:prog/print/near7
#
# Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de
# l'Empreinte n° 7 (zy.qx7, zy.qz7). Appelée seulement dans la même dimension.
#
# Appelée par : zy:prog/print/tr7
# Scores :
#   zy.qx7     Empreinte n° 7 (Ancre) : X de la dernière trace.
#   zy.qz7     Empreinte n° 7 (Ancre) : Z de la dernière trace.

# #near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de l'Ancre
scoreboard players operation #dx zy.tmp = #wx zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.qx7
scoreboard players operation #dz zy.tmp = #wz zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.qz7
execute if score #dx zy.tmp matches -299..299 if score #dz zy.tmp matches -299..299 run scoreboard players set #near zy.tmp 1
