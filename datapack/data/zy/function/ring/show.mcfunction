#> zy:ring/show
#
# Montre de nouveau l'anneau.
#
# Appelée par : zy:ring/follow

tag @s remove zy.hidden
data merge entity @s {view_range:1.5f}
