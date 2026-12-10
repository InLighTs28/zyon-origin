#> zy:ring/scale
#
# Change la taille de l'anneau avec une interpolation de 5 ticks. Macro : $(s).
#
# Appelée par : zy:ring/grow

$data merge entity @s {start_interpolation:0,interpolation_duration:5,transformation:{scale:[$(s)f,$(s)f,$(s)f]}}
