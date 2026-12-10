#> zy:ev/echo_ok
#
# Écho réussi : paquets rechargés, Flux et Résonance.
#
# Appelée par : zy:seal/touch
# Scores :
#   zy.epk     paquets chargés dans l'Émetteur.
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.gain    Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctp     contrat du jour : progression du joueur.

scoreboard players set #evdone zy.tmp 1
execute as @e[tag=zy.tgt,limit=1] run function zy:ev/clear
scoreboard players set @s zy.epk 9
scoreboard players add @s zy.res 250
scoreboard players add @s zy.gain 40
scoreboard players add @s zy.sync 25
execute as @e[tag=zy.tgt,limit=1] at @s run particle minecraft:end_rod ~ ~1 ~ 0.4 0.8 0.4 0.15 40 normal
function zy:msg/echo_ok
execute if score #ctype zy.ct matches 3 run scoreboard players add @a[tag=zy.cur,limit=1] zy.ctp 1
