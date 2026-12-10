#> zy:link/val/transfusion
#
# Valeur en direct affichée sous l'anneau pour un porteur de transfusion (#v1, #v2), avec la même formule que
# l'effet réel pour que l'affichage ne mente pas.
#
# Appelée par : zy:link/read
# Scores :
#   zy.xg      sur un porteur de Transfusion : gain en cours à reverser au ZyoN.

# ce qui circule vraiment avec ce porteur : dixièmes de la statistique ; #lm 1 = il reçoit de toi
scoreboard players operation #v1 zy.tmp = @s zy.xg
execute if score #v1 zy.tmp matches 1.. run scoreboard players set #lm zy.tmp 1
execute if score #v1 zy.tmp matches ..-1 run scoreboard players operation #v1 zy.tmp *= #m1 zy.tmp
scoreboard players operation #v1 zy.tmp /= #10 zy.tmp
