#> zy:ring/burst
#
# Animation de disparition (l'anneau éclate puis meurt dans ring/dying).
#
# Appelée par : zy:ring/burst_all, zy:ring/remove_type
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
#   zy.age     sur un anneau ou un effet : âge ou durée restante en ticks.
#   zy.rs      sur un porteur : rayon de l'anneau calculé à partir de zy.hw.
#   zy.stype   sur un sceau : son type (même numérotation que zy.sel).
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).

tag @s add zy.dying
scoreboard players set @s zy.uid 0
scoreboard players set @s zy.age 7
scoreboard players operation #v zy.tmp = @s zy.rs
scoreboard players set #k zy.tmp 5
scoreboard players operation #v zy.tmp *= #k zy.tmp
scoreboard players set #k zy.tmp 2
scoreboard players operation #v zy.tmp /= #k zy.tmp
function zy:util/dec
function zy:ring/scale_slow with storage zy:m dec
scoreboard players operation #type zy.tmp = @s zy.stype
scoreboard players operation #lay zy.tmp = @s zy.layer
scoreboard players set #mode zy.tmp 3
function zy:ring/glyph
function zy:ring/text with storage zy:m ring
data merge entity @s {brightness:{sky:6,block:6}}
