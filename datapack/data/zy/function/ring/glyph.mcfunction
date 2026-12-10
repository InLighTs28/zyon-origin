#> zy:ring/glyph
#
# Choisit la couleur et le modèle de l'anneau selon le type de sceau (#type) et la couche (#lay), dans le
# stockage zy:m ring.
#
# Appelée par : zy:ring/add, zy:ring/burst, zy:ring/recolor_one, zy:ring/shift_in

execute if score #type zy.tmp matches 0 run data modify storage zy:m ring.c set value 10840560
execute if score #type zy.tmp matches 0 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7100
execute if score #type zy.tmp matches 1 run data modify storage zy:m ring.c set value 15745096
execute if score #type zy.tmp matches 1 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7101
execute if score #type zy.tmp matches 2 run data modify storage zy:m ring.c set value 16750120
execute if score #type zy.tmp matches 2 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7102
execute if score #type zy.tmp matches 3 run data modify storage zy:m ring.c set value 4234495
execute if score #type zy.tmp matches 3 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7103
execute if score #type zy.tmp matches 4 run data modify storage zy:m ring.c set value 6347872
execute if score #type zy.tmp matches 4 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7104
execute if score #type zy.tmp matches 5 run data modify storage zy:m ring.c set value 14476543
execute if score #type zy.tmp matches 5 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7105
execute if score #type zy.tmp matches 6 run data modify storage zy:m ring.c set value 16762936
execute if score #type zy.tmp matches 6 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7106
execute if score #type zy.tmp matches 7 run data modify storage zy:m ring.c set value 15225064
execute if score #type zy.tmp matches 7 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7107
execute if score #type zy.tmp matches 8 run data modify storage zy:m ring.c set value 4253928
execute if score #type zy.tmp matches 8 if score #lay zy.tmp matches ..1 run data modify storage zy:m ring.m set value 7108
execute if score #lay zy.tmp matches 2 run data modify storage zy:m ring.m set value 7112
execute if score #lay zy.tmp matches 3 run data modify storage zy:m ring.m set value 7113
execute if score #lay zy.tmp matches 4 run data modify storage zy:m ring.m set value 7114
execute if score #mode zy.tmp matches 1 run data modify storage zy:m ring.c set value 16726072
execute if score #mode zy.tmp matches 2 run data modify storage zy:m ring.c set value 5921390
execute if score #mode zy.tmp matches 3 run data modify storage zy:m ring.c set value 2631732
execute if score #mode zy.tmp matches 4 run data modify storage zy:m ring.c set value 16764210
execute if score #mode zy.tmp matches 5 run data modify storage zy:m ring.c set value 10053375
execute if score #mode zy.tmp matches 6 run data modify storage zy:m ring.c set value 4251856
execute if score #mode zy.tmp matches 7 run data modify storage zy:m ring.c set value 16734696
