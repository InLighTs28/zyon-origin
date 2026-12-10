#> zy:type/momentum/untag
#
# Retire les 10 tags d'Élan (zy.mpull, zy.mpush, zy.mp1-4, zy.mq1-4) d'un joueur porteur, avant leur recalcul.
# Ces tags ne sont posés que sur des joueurs : une boucle sur les joueurs remplace dix parcours de toutes les
# entités.
#
# Exécutée en tant que chaque joueur scellé du ZyoN, par zy:core/half.
#
# Appelée par : zy:core/half

tag @s remove zy.mpull
tag @s remove zy.mpush
tag @s remove zy.mp1
tag @s remove zy.mp2
tag @s remove zy.mp3
tag @s remove zy.mp4
tag @s remove zy.mq1
tag @s remove zy.mq2
tag @s remove zy.mq3
tag @s remove zy.mq4
