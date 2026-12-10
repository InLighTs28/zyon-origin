#> zy:type/essence/apply/tx_attack
#
# Macro : pose le modificateur de Transfusion d'un porteur (attack) avec la valeur $(s) du stockage zy:m dec.
#
# Appelée par : zy:type/essence/bset

$attribute @s minecraft:generic.attack_damage modifier add zy:tx_attack $(s) add_value
