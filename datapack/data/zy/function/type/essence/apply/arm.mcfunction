#> zy:type/essence/apply/arm
#
# Macro : pose le modificateur d'attribut de Transfusion du ZyoN (arm). $(s) est la valeur décimale préparée
# par util/dec_signed dans le stockage zy:m dec. Une ligne qui commence par $ est une macro : $(s) y est
# remplacé par l'argument avant l'exécution.
#
# Appelée par : zy:type/essence/update/arm

$attribute @s minecraft:generic.armor modifier add zy:essence_armor $(s) add_value
