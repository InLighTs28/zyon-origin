#> zy:core/drift_roll
#
# Tirage de la Dérive : une fois que la Sync est à 0 depuis au moins 60 s, un tirage toutes les 20 s avec 1
# chance sur 6 (en moyenne 2 min de plus). Jamais pendant les 180 s de répit (zy.dcd) qui suivent une Dérive.
# Remplace l'ancien compte à rebours fixe de 10 s.
#
# Exécutée en tant que le ZyoN, par zy:core/pressure.
#
# Appelée par : zy:core/pressure
# Scores :
#   zy.idle    secondes passées avec la Sync à 0 ; la Dérive ne peut être tirée qu'à partir de 60.
#   zy.drf     1 pendant une Dérive de Sync (déclenchée au hasard, voir core/drift_roll).
#   zy.dtm     durée en secondes de la Dérive en cours (rappel à 30 s).

# un tirage toutes les 20 s une fois la Sync à 0 depuis une minute : 1 chance sur 6
scoreboard players operation #dr zy.tmp = @s zy.idle
scoreboard players operation #dr zy.tmp %= #k20 zy.tmp
execute unless score #dr zy.tmp matches 0 run return 0
execute store result score #dr zy.tmp run random value 1..6
execute unless score #dr zy.tmp matches 1 run return 0
scoreboard players set @s zy.drf 1
scoreboard players set @s zy.dtm 0
function zy:msg/drift
