#> zy:ring/queue_mount
#
# Prépare le montage de l'anneau sur un joueur : seul un pouvoir Apoli peut faire monter une entité sur un
# joueur, d'où les tags zy.mountme / zy.mounthost lus par zy:place.
#
# Appelée par : zy:ring/setup

tag @s add zy.mountme
tag @e[tag=zy.ringhost,type=player] add zy.mounthost
