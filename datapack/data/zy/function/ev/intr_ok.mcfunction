#> zy:ev/intr_ok
#
# Intrusion repoussée : Sync.
#
# Appelée par : zy:seal/touch
# Scores :
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctp     contrat du jour : progression du joueur.

scoreboard players set #evdone zy.tmp 1
execute as @e[tag=zy.tgt,limit=1] run function zy:ev/clear
scoreboard players add @s zy.sync 25
execute as @e[tag=zy.tgt,limit=1] at @s run particle minecraft:electric_spark ~ ~1 ~ 0.4 0.8 0.4 0.3 30 normal
function zy:msg/intr_ok
execute if score #ctype zy.ct matches 3 run scoreboard players add @a[tag=zy.cur,limit=1] zy.ctp 1
