#> zy:admin/print_take
#
# Retire une Empreinte : {name:"Pseudo",n:3}.
#
# Appelée par : zy:admin/help

# op : /function zy:admin/print_take {name:"Steve",n:3}
$scoreboard players set #pn zy.tmp $(n)
$execute as $(name) run function zy:prog/print/take
