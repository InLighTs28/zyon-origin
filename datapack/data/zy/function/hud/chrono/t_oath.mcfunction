#> zy:hud/chrono/t_oath
#
# Candidat « oath » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur)
# s'il est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_ring
# Scores :
#   zy.oath    Serment : secondes restantes de l'effet en cours.

execute unless score @s zy.oath matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.oath
scoreboard players set #tl zy.tmp 160
scoreboard players set #tm zy.tmp 2000040
return 1
