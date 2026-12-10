#> zy:ring/shift_in
#
# Une couche intérieure a disparu : l'anneau descend d'une couche.
#
# Appelée par : zy:ring/remove_type
# Scores :
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).
#   zy.stype   sur un sceau : son type (même numérotation que zy.sel).

scoreboard players remove @s zy.layer 1
scoreboard players set #mode zy.tmp 0
scoreboard players operation #type zy.tmp = @s zy.stype
scoreboard players operation #lay zy.tmp = @s zy.layer
function zy:ring/glyph
function zy:ring/text with storage zy:m ring
