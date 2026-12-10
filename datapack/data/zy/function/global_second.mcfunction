#> zy:global_second
#
# Travail global fait une fois par seconde pour tout le monde (pas par ZyoN) : nettoyage des sceaux orphelins,
# rotation des anneaux, autorisation des /trigger, mode multijoueur.
#
# Appelée par : zy:tick
# Scores :
#   zy.t       horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute.
#   zy.given   sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder.
#   zy.i0      Siphon : débit d'entrée (0 à 4).
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).

scoreboard players set #t zy.t 0
execute as @e[scores={zy.given=1..}] unless entity @s[tag=zy.s0,scores={zy.i0=1..}] run scoreboard players remove @s zy.given 1
execute as @e[tag=zy.m] run function zy:seal/check_owner
tag @e[tag=zy.lit,predicate=!zy:on_fire] remove zy.lit
execute as @e[type=item_display,tag=zy.ring] if items entity @s contents minecraft:leather_horse_armor run function zy:ring/migrate
execute as @e[type=item_display,tag=zy.ring] run function zy:ring/spin
scoreboard players enable @a[tag=zy.z] zy.cfg
execute as @a[tag=zy.debug] run function zy:debug/sidebar_tick
scoreboard players enable @a zy.ok
function zy:multi/global
