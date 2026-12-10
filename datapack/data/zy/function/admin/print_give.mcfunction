#> zy:admin/print_give
#
# Donne une Empreinte : {name:"Pseudo",n:3} (n = 2 Relais … 7 Ancre).
#
# Appelée par : zy:admin/help

# op : /function zy:admin/print_give {name:"Steve",n:3}  (n = 2 Relais .. 7 Ancre)
$scoreboard players set #pn zy.tmp $(n)
$execute as $(name) at @s run function zy:prog/print/give
