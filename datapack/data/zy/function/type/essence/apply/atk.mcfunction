#> zy:type/essence/apply/atk
#
# Macro : pose le modificateur d'attribut de Transfusion du ZyoN (atk). $(s) est la valeur décimale préparée
# par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une macro : $(s) y est
# remplacé par l'argument avant l'exécution.
#
# Appelée par : zy:type/essence/update/atk

$attribute @s minecraft:generic.attack_damage modifier add zy:essence_strength $(s) add_value
