#> zy:multi/boss/won
#
# La Dérive est tuée (progrès caché zy:multi/drift_kill) : récompenses et retour des sceaux.
#
# Exécutée en tant que le joueur qui a porté le coup fatal.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.stol    boss Dérive : sceaux volés par le boss à ce joueur.
#   zy.bft     boss Dérive : ticks de recharge entre deux attaques.

# en tant que joueur qui a porté le coup fatal
advancement revoke @s only zy:multi/drift_kill
execute unless score #boss zy.ct matches 1 run return 0
scoreboard players set #boss zy.ct 0
bossbar remove zy:drift
tag @s add zy.bfight
tellraw @a ["", {"translate": "zy.mp.boss.won", "fallback": "◆ The Drift has fallen. Fighters: ", "color": "#a569f0"}, {"selector": "@a[tag=zy.bfight]", "color": "white"}]
execute as @a[tag=zy.bfight] at @s run function zy:multi/boss/reward
scoreboard players reset * zy.stol
scoreboard players reset * zy.bft
tag @a remove zy.bfight
execute as @a[tag=zy.z] run function zy:core/stats
