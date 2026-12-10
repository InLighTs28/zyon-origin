#> zy:emitter/apply
#
# Pose le sceau sur la cible du paquet, comme un toucher (seal/touch).
#
# Appelée par : pouvoir emitter
# Scores :
#   zy.ehit    1 quand un paquet a touché, posé par le pouvoir zy:emitter.
#   zy.charge  1 pendant qu'un toucher chargé est armé.

scoreboard players set @s zy.ehit 0
tag @s add zy.viapkt
tag @e[tag=zy.ptgt] add zy.tgt
tag @e[tag=zy.ptgt] remove zy.ptgt
execute if entity @e[tag=zy.tgt,limit=1] run function zy:seal/touch
execute unless entity @e[tag=zy.tgt,limit=1] run scoreboard players set @s zy.charge 0
tag @s remove zy.viapkt
