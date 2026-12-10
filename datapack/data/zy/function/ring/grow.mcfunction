#> zy:ring/grow
#
# Animation d'apparition : l'anneau grossit.
#
# Appelée par : zy:ring/follow
# Scores :
#   zy.age     sur un anneau ou un effet : âge ou durée restante en ticks.
#   zy.rs      sur un porteur : rayon de l'anneau calculé à partir de zy.hw.

scoreboard players set @s zy.age -1
scoreboard players operation #v zy.tmp = @s zy.rs
scoreboard players set #k zy.tmp 5
scoreboard players operation #v zy.tmp *= #k zy.tmp
scoreboard players set #k zy.tmp 4
scoreboard players operation #v zy.tmp /= #k zy.tmp
function zy:util/dec
function zy:ring/scale with storage zy:m dec
