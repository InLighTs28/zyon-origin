#> zy:ring/settle
#
# Fin d'apparition : l'anneau prend lentement sa taille finale.
#
# Appelée par : zy:ring/follow
# Scores :
#   zy.age     sur un anneau ou un effet : âge ou durée restante en ticks.
#   zy.rs      sur un porteur : rayon de l'anneau calculé à partir de zy.hw.

scoreboard players set @s zy.age -100
scoreboard players operation #v zy.tmp = @s zy.rs
function zy:util/dec
function zy:ring/scale_slow with storage zy:m dec
