#> zy:type/momentum/second
#
# Élan, chaque seconde : chaque porteur cède jusqu'à 30 % de sa vitesse (× efficacité × ENTRÉE), le ZyoN la
# gagne, du plus proche au plus loin, jusqu'à +30 %. À somme nulle.
#
# Exécutée en tant que le ZyoN.
#
# Appelée par : zy:core/second
# Scores :
#   zy.mgp     Élan : vitesse de vol plané de la seconde précédente.

# en tant que ZyoN, chaque seconde : chaque porteur d'Élan donne jusqu'à 30 % de sa vitesse (x efficacité x ENTRÉE/4), tu la gagnes,
# les plus proches d'abord, jusqu'à +0,03 (+30 % de la vitesse de marche d'un joueur)
scoreboard players set #bs zy.tmp 300
scoreboard players set #ms zy.tmp 0
execute as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,sort=nearest] run function zy:type/momentum/take
execute unless score #ms zy.tmp = @s zy.mgp run function zy:type/momentum/gain
