#> zy:prog/print/give
#
# Aiguillage : accorde l'Empreinte n° #pn (admin/print_give).
#
# Appelée par : zy:admin/print_give

execute if score #pn zy.tmp matches 2 run function zy:prog/print/g2
execute if score #pn zy.tmp matches 3 run function zy:prog/print/g3
execute if score #pn zy.tmp matches 4 run function zy:prog/print/g4
execute if score #pn zy.tmp matches 5 run function zy:prog/print/g5
execute if score #pn zy.tmp matches 6 run function zy:prog/print/g6
execute if score #pn zy.tmp matches 7 run function zy:prog/print/g7
