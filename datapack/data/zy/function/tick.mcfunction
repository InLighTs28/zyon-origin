#> zy:tick
#
# Boucle principale, 20 fois par seconde (tag #minecraft:tick). Elle ne fait presque rien elle-même : elle
# choisit QUI doit travailler (« execute as … run function ») et délègue. C'est le modèle à retenir : une
# boucle courte qui distribue, et des fonctions spécialisées. Toute la logique d'un ZyoN passe par
# zy:core/tick.
#
# Appelée par : #minecraft:tick
# Scores :
#   zy.t       horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute.
#   zy.death   compteur de morts de Minecraft (critère deathCount). Passe à 1 quand le joueur meurt.
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

# Horloge globale : #t avance d'un cran par tick. Le modulo 20 juste en dessous donne « une fois par seconde »
# sans avoir à lancer un deuxième tick.
scoreboard players add #t zy.t 1
execute as @a[scores={zy.death=1..}] run function zy:core/death
execute as @a[scores={zy.ok=1..}] run function zy:pact/accept
execute as @a[scores={zy.ok=..-1}] run function zy:pact/neg
execute as @a[tag=zy.deny] run function zy:slots/deny_tick
execute as @a[tag=zy.m] run function zy:multi/react/tp
execute as @a[tag=zy.z] run function zy:core/heartbeat
# « as » change QUI exécute (@s devient chaque ZyoN), « at » change OÙ (la position et la rotation de ce
# joueur). Toute la suite peut donc écrire @s et ~ ~ ~ sans chercher le joueur.
execute as @a[tag=zy.z] at @s run function zy:core/tick
execute as @a[scores={zy.cfg=1..}] run function zy:cfg/run
execute as @e[type=item_display,tag=zy.ring] run function zy:ring/follow
execute as @e[type=item_display,tag=zy.pkt] at @s run function zy:emitter/packet_tick
execute if score #t zy.t matches 20.. run function zy:global_second
