#> zy:ring/recolor_one
#
# Recolore un anneau.
#
# Exécutée en tant que l'anneau.
#
# Appelée par : zy:ring/recolor
# Scores :
#   zy.stype   sur un sceau : son type (même numérotation que zy.sel).
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).

scoreboard players operation #type zy.tmp = @s zy.stype
scoreboard players operation #lay zy.tmp = @s zy.layer
function zy:ring/glyph
function zy:ring/text with storage zy:m ring
