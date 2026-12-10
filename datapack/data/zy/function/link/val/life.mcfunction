#> zy:link/val/life
#
# Valeur en direct affichée sous l'anneau pour un porteur de life (#v1, #v2), avec la même formule que l'effet
# réel pour que l'affichage ne mente pas.
#
# Appelée par : zy:link/read
# Scores :
#   zy.i1      Vie : débit d'entrée (0 à 4).
#   zy.eff     sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
#   zy.o1      Vie : débit de sortie (0 à 4).

# % de chaque blessure que ce porteur envoie dans le réseau / % de sa part qu'il prend
scoreboard players operation #v1 zy.tmp = #rate zy.tmp
scoreboard players operation #v1 zy.tmp *= @s zy.i1
scoreboard players operation #v1 zy.tmp /= #k4 zy.tmp
scoreboard players operation #v2 zy.tmp = @s zy.eff
scoreboard players operation #v2 zy.tmp *= @s zy.o1
scoreboard players operation #v2 zy.tmp /= #k4 zy.tmp
