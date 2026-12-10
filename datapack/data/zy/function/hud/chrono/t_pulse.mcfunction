#> zy:hud/chrono/t_pulse
#
# Candidat « pulse » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur)
# s'il est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_ring
# Scores :
#   zy.pulse   Impulsion : ticks restants de l'effet en cours.

execute unless score @s zy.pulse matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.pulse
scoreboard players set #tl zy.tmp 100
scoreboard players set #tm zy.tmp 1000020
return 1
