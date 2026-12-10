#> zy:multi/team/give
#
# Transfert de Flux entre partenaires (coût d'un côté, gain de l'autre) et particules.
#
# Appelée par : zy:multi/team/share
# Scores :
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.
#   zy.gain    Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine.

scoreboard players add @s zy.cost 10
scoreboard players add @a[tag=zy.mfx,limit=1] zy.gain 8
particle minecraft:dust{color:[1.0,0.75,0.25],scale:0.8} ~ ~1 ~ 0.3 0.5 0.3 0 6 normal
execute at @a[tag=zy.mfx,limit=1] run particle minecraft:dust{color:[1.0,0.75,0.25],scale:0.8} ~ ~1 ~ 0.3 0.5 0.3 0 6 normal
