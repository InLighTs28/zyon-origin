#> zy:type/essence/apply/tx_health
#
# Macro : pose le modificateur de Transfusion d'un porteur (health) avec la valeur $(s) du stockage zy:m dec.
#
# Appelée par : zy:type/essence/bset

$attribute @s minecraft:generic.max_health modifier add zy:tx_health $(s) add_value
