#> zy:type/momentum/sling
#
# Fronde (rupture, palier 4) : marque le porteur pour le pouvoir zy:sling, qui le projette.
#
# Appelée par : zy:type/momentum/release
# Scores :
#   zy.sling   1 quand le pouvoir zy:sling doit propulser le ZyoN (sceau d'Élan).

# lu ensuite par le pouvoir zy:sling (la vélocité Apoli marche aussi sur les joueurs)
tag @s add zy.slingme
scoreboard players set @a[tag=zy.cur,limit=1] zy.sling 1
