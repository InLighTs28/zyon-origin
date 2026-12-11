#> zy:prog/print/near2
#
# Met #near à 1 si l'endroit actuel (#wx, #wz) est à moins de 300 blocs, en x et en z, de la dernière trace de
# l'Empreinte n° 2 (zy.qx2, zy.qz2). Appelée seulement dans la même dimension.
#
# Appelée par : zy:prog/print/tr2
# Scores :
#   zy.qx2     Empreinte n° 2 (Relais) : X de la dernière trace.
#   zy.qz2     Empreinte n° 2 (Relais) : Z de la dernière trace.

# #near = 1 quand cet endroit est à moins de 300 blocs (en x et en z) de la dernière trace de l'Empreinte du Relais
scoreboard players operation #dx zy.tmp = #wx zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.qx2
scoreboard players operation #dz zy.tmp = #wz zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.qz2
execute if score #dx zy.tmp matches -299..299 if score #dz zy.tmp matches -299..299 run scoreboard players set #near zy.tmp 1
