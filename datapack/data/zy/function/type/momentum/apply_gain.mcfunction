#> zy:type/momentum/apply_gain
#
# Macro : ajoute le modificateur de vitesse $(s) au ZyoN.
#
# Appelée par : zy:type/momentum/gain

$attribute @s minecraft:generic.movement_speed modifier add zy:momentum_gain $(s) add_value
