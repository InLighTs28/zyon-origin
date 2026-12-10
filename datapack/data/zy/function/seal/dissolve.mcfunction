#> zy:seal/dissolve
#
# Dissout tout le réseau (appui long).
#
# Appelée par : zy:seal/dissolve_all, zy:seal/shatter_logic

execute as @e[tag=zy.owned] run function zy:seal/clear
function zy:msg/dissolved
