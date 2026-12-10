#> zy:multi/boss/hit
#
# Un joueur a frappé la Dérive (progrès caché zy:multi/drift_hit) : il compte comme combattant 10 s. Le
# progrès est aussitôt révoqué pour pouvoir se redéclencher : astuce classique pour détecter un événement.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.bft     boss Dérive : ticks de recharge entre deux attaques.

advancement revoke @s only zy:multi/drift_hit
scoreboard players set @s zy.bft 10
tag @s add zy.bfight
