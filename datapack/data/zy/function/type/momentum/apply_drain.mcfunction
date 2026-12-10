#> zy:type/momentum/apply_drain
#
# Macro : ajoute le modificateur de vitesse $(s) au porteur.
#
# Appelée par : zy:type/momentum/drain

$attribute @s minecraft:generic.movement_speed modifier add zy:momentum_drain $(s) add_value
