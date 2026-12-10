#> zy:hud/chrono/t_lock
#
# Candidat « lock » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur)
# s'il est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_ring
# Scores :
#   zy.lock    verrou de surcharge : ticks pendant lesquels poser un sceau est interdit.
#   zy.a13     augmentation « Serment stable » : rang acheté (0 = non prise).

execute unless score @s zy.lock matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.lock
scoreboard players set #tl zy.tmp 1200
execute if score @s zy.a13 matches 1 run scoreboard players set #tl zy.tmp 600
scoreboard players set #tm zy.tmp 3000060
return 1
