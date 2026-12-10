#> zy:ring/scale_slow
#
# Change la taille de l'anneau avec une interpolation de 6 ticks. Macro : $(s).
#
# Appelée par : zy:ring/burst, zy:ring/settle

$data merge entity @s {start_interpolation:0,interpolation_duration:6,transformation:{scale:[$(s)f,$(s)f,$(s)f]}}
