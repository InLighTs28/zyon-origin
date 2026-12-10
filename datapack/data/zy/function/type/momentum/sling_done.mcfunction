#> zy:type/momentum/sling_done
#
# Fin de la fronde : retire les marques.
#
# Appelée par : pouvoir sling
# Scores :
#   zy.sling   1 quand le pouvoir zy:sling doit propulser le ZyoN (sceau d'Élan).

tag @e[tag=zy.slingme] remove zy.slingme
scoreboard players set @s zy.sling 0
