#> zy:prog/print/take
#
# Aiguillage : retire l'Empreinte n° #pn (admin/print_take).
#
# Appelée par : zy:admin/print_take

execute if score #pn zy.tmp matches 2 run function zy:prog/print/t2
execute if score #pn zy.tmp matches 3 run function zy:prog/print/t3
execute if score #pn zy.tmp matches 4 run function zy:prog/print/t4
execute if score #pn zy.tmp matches 5 run function zy:prog/print/t5
execute if score #pn zy.tmp matches 6 run function zy:prog/print/t6
execute if score #pn zy.tmp matches 7 run function zy:prog/print/t7
