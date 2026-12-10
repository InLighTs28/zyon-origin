#> zy:type/alteration/source
#
# Porteur qui envoie : copie sa liste d'effets (active_effects) dans le stockage zy:alt fx.
#
# Exécutée en tant que le porteur source.
#
# Appelée par : zy:type/alteration/release, zy:type/alteration/second
# Scores :
#   zy.i4      Altération : débit d'entrée (0 à 4).

# en tant que porteur qui envoie (ENTRÉE > 0)
data modify storage zy:alt fx set from entity @s active_effects
execute unless data storage zy:alt fx[0] run return 0
scoreboard players operation #ain zy.tmp = @s zy.i4
execute if score #rel zy.tmp matches 1 run scoreboard players set #ain zy.tmp 4
tag @s add zy.asrc
function zy:type/alteration/each
tag @s remove zy.asrc
