#> zy:aim/none
#
# Rien n'est visé : message « aucune cible ».
#
# Appelée par : zy:aim/shatter

tag @s add zy.cur
function zy:msg/aim_none
tag @s remove zy.cur
