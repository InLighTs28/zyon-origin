#> zy:ev/start
#
# Choisit et lance un événement réseau sur un porteur au hasard. Le prochain est programmé entre 1 et 2 jours
# Minecraft (plus souvent aux hauts paliers). Les types débloqués dépendent du palier.
#
# Appelée par : zy:core/pressure, zy:debug/event
# Scores :
#   zy.evcd    sur un sceau : ticks avant le prochain événement possible.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).
#   zy.etier   niveau de l'Émetteur tenu en main secondaire (0 = aucun, 1 à 4 = Mk I à IV).
#   zy.mtier   niveau de l'Émetteur tenu en main principale (0 = aucun).

# prochain événement : 1 à 2 jours Minecraft de réseau actif au début, 0,5 à 1 jour au palier 6+
execute store result score @s zy.evcd run random value 1200..2400
execute if score @s zy.tier matches 2..3 store result score @s zy.evcd run random value 1000..2000
execute if score @s zy.tier matches 4..5 store result score @s zy.evcd run random value 800..1700
execute if score @s zy.tier matches 6.. store result score @s zy.evcd run random value 600..1200
tag @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0},sort=random,limit=1] add zy.evnew
execute unless entity @e[tag=zy.evnew,limit=1] run return 0
# la réserve grandit avec le palier : 1 pic, 2 dérive (P1), 3 intrusion (P3), 4 écho (P4), 5 cascade (P6)
execute store result score #r zy.tmp run random value 1..100
scoreboard players set #k zy.tmp 1
execute if score @s zy.tier matches 1..2 if score #r zy.tmp matches 61.. run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 3 if score #r zy.tmp matches 41..70 run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 3 if score #r zy.tmp matches 71.. run scoreboard players set #k zy.tmp 3
execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 26..45 run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 46..70 run scoreboard players set #k zy.tmp 3
execute if score @s zy.tier matches 4..5 if score #r zy.tmp matches 71.. run scoreboard players set #k zy.tmp 4
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 21..35 run scoreboard players set #k zy.tmp 2
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 36..55 run scoreboard players set #k zy.tmp 3
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 56..75 run scoreboard players set #k zy.tmp 4
execute if score @s zy.tier matches 6.. if score #r zy.tmp matches 76.. run scoreboard players set #k zy.tmp 5
# L'Écho demande un Émetteur, la Cascade un deuxième porteur libre
execute if score #k zy.tmp matches 4 if score @s zy.etier matches 0 if score @s zy.mtier matches 0 run scoreboard players set #k zy.tmp 1
execute if score #k zy.tmp matches 5 unless entity @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0},tag=!zy.evnew,limit=1] run scoreboard players set #k zy.tmp 3
execute if score #k zy.tmp matches 1 as @e[tag=zy.evnew] run function zy:ev/spike_begin
execute if score #k zy.tmp matches 2 if function zy:multi/boss/can run scoreboard players set #k zy.tmp 9
execute if score #k zy.tmp matches 2 as @e[tag=zy.evnew] run function zy:ev/drift_begin
execute if score #k zy.tmp matches 9 run function zy:multi/boss/spawn
execute if score #k zy.tmp matches 3 as @e[tag=zy.evnew] run function zy:ev/intr_begin
execute if score #k zy.tmp matches 4 as @e[tag=zy.evnew] run function zy:ev/echo_begin
execute if score #k zy.tmp matches 5 as @e[tag=zy.evnew] run function zy:ev/casc_begin
execute if score #k zy.tmp matches 5 as @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,scores={zy.evt=..0},tag=!zy.evnew,sort=random,limit=1] run function zy:ev/casc_begin
execute if score #k zy.tmp matches 5 run function zy:msg/ev_casc
tag @e[tag=zy.evnew] remove zy.evnew
