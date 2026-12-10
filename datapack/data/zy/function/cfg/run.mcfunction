#> zy:cfg/run
#
# Réglages du joueur par /trigger zy.cfg set <n> : 1 HUD, 2-5 pages de la console, 4 aide, 6 contrat, 7 onglet
# Équipe, 8 Empreintes, 9 point de visée, 20-25 profils d'Émetteur. Un trigger est le seul score qu'un joueur
# non-opérateur peut modifier : c'est la façon standard d'offrir des boutons dans le chat. La première ligne
# refuse tout joueur qui n'est pas ZyoN.
#
# Appelée par : zy:tick
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).
#   zy.mpage   page de la console à ouvrir.

execute unless entity @s[tag=zy.z] run return run scoreboard players reset @s zy.cfg
execute if score @s zy.cfg matches 1 run function zy:cfg/hud_cycle
execute if score @s zy.cfg matches 4 run function zy:cfg/help
execute if score @s zy.cfg matches 9 run function zy:cfg/aim_dot
execute if score @s zy.cfg matches 2 run scoreboard players set @s zy.mpage 1
execute if score @s zy.cfg matches 3 run scoreboard players set @s zy.mpage 2
execute if score @s zy.cfg matches 5 run scoreboard players set @s zy.mpage 3
execute if score @s zy.cfg matches 2..5 unless score @s zy.cfg matches 4 run function zy:menu/open
execute if score @s zy.cfg matches 6 run function zy:multi/ct/status
execute if score @s zy.cfg matches 7 run scoreboard players set @s zy.mpage 4
execute if score @s zy.cfg matches 7 run function zy:menu/open
execute if score @s zy.cfg matches 20 run function zy:multi/prof/off
execute if score @s zy.cfg matches 21 run function zy:multi/prof/use1
execute if score @s zy.cfg matches 22 run function zy:multi/prof/use2
execute if score @s zy.cfg matches 23 run function zy:multi/prof/use3
execute if score @s zy.cfg matches 24 run function zy:multi/prof/save
execute if score @s zy.cfg matches 25 run function zy:multi/prof/share
execute if score @s zy.cfg matches 8 run scoreboard players set @s zy.mpage 5
execute if score @s zy.cfg matches 8 run function zy:prog/status
execute if score @s zy.cfg matches 8 run function zy:menu/open
scoreboard players set @s zy.cfg 0
scoreboard players enable @s zy.cfg
