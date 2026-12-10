#> zy:slots/claim
#
# Le joueur prend l'origine : il prend une place ZyoN s'il en reste, sinon il est refusé.
#
# Exécutée en tant que le joueur, par le pouvoir zy:slot (apoli:action_on_callback).
#
# Appelée par : pouvoir slot
# Scores :
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

# en tant que joueur ZyoN (pouvoir zy:slot, origine obtenue ou joueur chargé) : prendre une place ou être refusé
execute if score @s zy.slot matches 1 run return 0
execute if entity @s[tag=zy.deny] run return 0
execute if score #slots zy.cfg matches 1.. if score #held zy.slot >= #slots zy.cfg run return run function zy:slots/deny
function zy:slots/take
