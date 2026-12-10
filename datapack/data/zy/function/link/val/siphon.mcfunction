#> zy:link/val/siphon
#
# Valeur en direct affichée sous l'anneau pour un porteur de siphon (#v1, #v2), avec la même formule que
# l'effet réel pour que l'affichage ne mente pas.
#
# Appelée par : zy:link/read

# même formule que type/siphon/second : dixièmes de Flux par seconde, puis la fatigue en %
function zy:type/siphon/yield
scoreboard players operation #v1 zy.tmp = #g zy.tmp
scoreboard players operation #v2 zy.tmp = #fat zy.tmp
