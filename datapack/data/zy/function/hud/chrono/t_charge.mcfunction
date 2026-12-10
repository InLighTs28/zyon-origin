#> zy:hud/chrono/t_charge
#
# Candidat « charge » pour l'anneau : renvoie 1 et remplit #tr (restant), #tl (durée), #tm (mode et couleur)
# s'il est actif, sinon 0.
#
# Appelée par : zy:hud/chrono/s_tl
# Scores :
#   zy.charge  1 pendant qu'un toucher chargé est armé.
#   zy.a11     augmentation « Charge persistante » : rang acheté (0 = non prise).
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).

execute unless score @s zy.charge matches 1.. run return 0
scoreboard players operation #tr zy.tmp = @s zy.charge
scoreboard players set #tl zy.tmp 100
execute if score @s zy.a11 matches 1 run scoreboard players set #tl zy.tmp 200
scoreboard players set #tm zy.tmp 6000040
execute if score @s zy.cmode matches 2 run scoreboard players set #tm zy.tmp 7000040
return 1
