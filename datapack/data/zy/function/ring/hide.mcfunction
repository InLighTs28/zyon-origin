#> zy:ring/hide
#
# Cache l'anneau (porteur effacé par la Perception) : view_range à 0.
#
# Appelée par : zy:ring/follow

tag @s add zy.hidden
data merge entity @s {view_range:0f}
