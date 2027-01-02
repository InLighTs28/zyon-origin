#> zy:type/relay/arc
#
# Arc électrique sur un hostile. Macro : $(d) dégâts.
#
# Exécutée en tant que l'hostile
#
# Appelée par : zy:type/relay/release

$damage @s $(d) zy:overload by @a[tag=zy.cur,limit=1]
effect give @s minecraft:slowness 2 1 true
particle minecraft:electric_spark ~ ~1 ~ 0.2 0.5 0.2 0.3 16 normal
particle minecraft:end_rod ~ ~1 ~ 0.1 0.4 0.1 0.02 4 normal
