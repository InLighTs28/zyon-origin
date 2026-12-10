#> zy:slots/release
#
# Le joueur quitte l'origine : sa place est libérée.
#
# Exécutée en tant que le joueur, par zy:slot.
#
# Appelée par : pouvoir slot
# Scores :
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.

# en tant que joueur qui perd l'origine ZyoN (pouvoir zy:slot)
execute unless score @s zy.slot matches 1 run return 0
scoreboard players set @s zy.slot 0
scoreboard players remove #held zy.slot 1
execute if score #held zy.slot matches ..-1 run scoreboard players set #held zy.slot 0
function zy:slots/name
function zy:slots/unlist with storage zy:slots e
