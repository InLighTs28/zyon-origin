#> zy:multi/boss/escape
#
# La Dérive s'enfuit : boss retiré, places de sceau rendues.
#
# Appelée par : zy:admin/drift_end, zy:multi/boss/missing, zy:multi/boss/second
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.stol    boss Dérive : sceaux volés par le boss à ce joueur.
#   zy.bft     boss Dérive : ticks de recharge entre deux attaques.

scoreboard players set #boss zy.ct 0
kill @e[type=minecraft:vex,tag=zy.dboss]
bossbar remove zy:drift
scoreboard players reset * zy.stol
scoreboard players reset * zy.bft
tag @a remove zy.bfight
execute as @a[tag=zy.z] run function zy:core/stats
execute as @a[tag=zy.z] run function zy:multi/boss/gone_msg
