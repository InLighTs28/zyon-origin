#> zy:type/essence/apply/tx_armor
#
# Macro : pose le modificateur de Transfusion d'un porteur (armor) avec la valeur $(s) du stockage zy:m dec.
#
# Appelée par : zy:type/essence/bset

$attribute @s minecraft:generic.armor modifier add zy:tx_armor $(s) add_value
