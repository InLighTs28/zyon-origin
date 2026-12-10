#> zy:multi/hack/cut
#
# Coupure : le sceau piraté est détruit.
#
# Exécutée en tant que le porteur piraté.
#
# Appelée par : zy:multi/hack/done

particle minecraft:smoke ~ ~1 ~ 0.3 0.6 0.3 0.02 20 normal
playsound zy:seal.shatter player @a ~ ~ ~ 0.8 1.2
function zy:seal/clear
