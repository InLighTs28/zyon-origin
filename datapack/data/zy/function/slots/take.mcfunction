#> zy:slots/take
#
# Prend une place : zy.slot = 1, compteur global #held, nom retiré de la liste des absents.
#
# Appelée par : zy:admin/slots_reset, zy:slots/claim
# Scores :
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.

scoreboard players set @s zy.slot 1
scoreboard players add #held zy.slot 1
function zy:slots/name
function zy:slots/unlist with storage zy:slots e
data modify storage zy:slots names append from storage zy:slots e
