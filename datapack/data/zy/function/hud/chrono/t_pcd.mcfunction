#> zy:hud/chrono/t_pcd
#
# Candidat « pcd » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il
# est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_ring
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pulsecd Impulsion : ticks restants avant de pouvoir la relancer.
#   zy.a12     augmentation « Impulsion rapide » : rang acheté (0 = non prise).

execute unless score @s zy.tier matches 5.. run return 0
execute unless score @s zy.pulsecd matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.pulsecd
scoreboard players set #tl zy.tmp 600
execute if score @s zy.a12 matches 1 run scoreboard players set #tl zy.tmp 400
scoreboard players set #tm zy.tmp 4100000
return 1
