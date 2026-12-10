#> zy:aim/dot
#
# Point de visée pour les caméras décalées ou inclinées (Punchy, caméra à l'épaule) : pendant la visée (main
# chargée ou Émetteur en main principale), toutes les 2 ticks, une petite particule visible seulement par le
# ZyoN montre où le rayon du serveur tombe vraiment. Désactivable : /trigger zy.cfg set 9.
#
# Exécutée en tant que le ZyoN, par zy:core/tick.
#
# Appelée par : zy:core/tick
# Scores :
#   zy.t       horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute.

# en tant que le ZyoN, pendant la visée (main chargée ou Émetteur en main principale), toutes les 2 ticks : montre à lui seul
# où tombe vraiment le rayon du serveur. Avec une caméra à l'épaule ou inclinée, le réticule ne correspond plus.
scoreboard players operation #dp zy.tmp = #t zy.t
scoreboard players operation #dp zy.tmp %= #2 zy.tmp
execute if score #dp zy.tmp matches 1 run return 0
scoreboard players set #dr zy.tmp 0
execute anchored eyes positioned ^ ^ ^0.5 run function zy:aim/dot_step
