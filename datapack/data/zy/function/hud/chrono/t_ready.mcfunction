#> zy:hud/chrono/t_ready
#
# Candidat « ready » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur)
# s'il est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_ring
# Scores :
#   zy.hrdy    ticks restants de l'annonce « prête ».

execute unless score @s zy.hrdy matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.hrdy
scoreboard players set #tl zy.tmp 20
scoreboard players set #tm zy.tmp 5100000
return 1
