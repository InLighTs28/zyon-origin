#> zy:ring/offset_apply
#
# Macro : translation verticale $(s) de l'anneau.
#
# Appelée par : zy:ring/offset

$data merge entity @s {transformation:{translation:[0f,$(s)f,0f]}}
