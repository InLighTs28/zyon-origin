#> zy:type/essence/apply/hp
#
# Macro : pose le modificateur d'attribut de Transfusion du ZyoN (hp). $(s) est la valeur décimale préparée
# par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une macro : $(s) y est
# remplacé par l'argument avant l'exécution.
#
# Appelée par : zy:type/essence/update/hp

$attribute @s minecraft:generic.max_health modifier add zy:essence_health $(s) add_value
