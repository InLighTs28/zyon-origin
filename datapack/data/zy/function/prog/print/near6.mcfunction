#> zy:prog/print/near6
#
# Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de
# l'Empreinte n° 6 (zy.qx6, zy.qz6). Appelée seulement dans la même dimension.
#
# Appelée par : zy:prog/print/tr6
# Scores :
#   zy.qx6     Empreinte n° 6 (Transfusion) : X de la dernière trace.
#   zy.qz6     Empreinte n° 6 (Transfusion) : Z de la dernière trace.

# #near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte de la Transfusion
scoreboard players operation #dx zy.tmp = #wx zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.qx6
scoreboard players operation #dz zy.tmp = #wz zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.qz6
execute if score #dx zy.tmp matches -299..299 if score #dz zy.tmp matches -299..299 run scoreboard players set #near zy.tmp 1
