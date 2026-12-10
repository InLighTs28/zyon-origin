#> zy:hud/chrono/t_ess
#
# Candidat « ess » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur) s'il
# est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_tl
# Scores :
#   zy.esskeep Transfusion : ticks restants des bonus gardés après le retrait du sceau.

execute unless score @s zy.esskeep matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.esskeep
scoreboard players set #tl zy.tmp 200
scoreboard players set #tm zy.tmp 8000040
return 1
