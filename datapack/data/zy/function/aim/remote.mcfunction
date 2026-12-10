#> zy:aim/remote
#
# Contact à distance (augmentation) : lance un rayon depuis les yeux pour trouver le premier être vivant à
# moins de 6 blocs, en traversant les blocs du tag #zy:see_through.
#
# Exécutée en tant que le ZyoN.
#
# Appelée par : pouvoir place

# en tant que ZyoN : Contact à distance (augmentation) — le premier être vivant à moins de 6 blocs de la visée, à travers les blocs transparents
tag @s add zy.rcs
scoreboard players set #ray zy.tmp 0
execute anchored eyes positioned ^ ^ ^0.4 run function zy:aim/remote_step
tag @s remove zy.rcs
