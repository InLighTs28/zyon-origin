#> zy:cfg/aim_dot
#
# Réglage /trigger zy.cfg set 9 : affiche ou masque le point de visée (zy.adot).
#
# Appelée par : zy:cfg/run
# Scores :
#   zy.adot    point de visée : 1 = masqué, sinon affiché pendant la visée (/trigger zy.cfg set 9).
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

execute if score @s zy.adot matches 1 run scoreboard players set #a zy.tmp 0
execute unless score @s zy.adot matches 1 run scoreboard players set #a zy.tmp 1
scoreboard players operation @s zy.adot = #a zy.tmp
execute if score @s zy.adot matches 1 run tellraw @s [{"text": "◆ ", "color": "aqua"}, {"translate": "zy.cfg.dot_off", "fallback": "Aim point hidden.", "color": "gray"}]
execute unless score @s zy.adot matches 1 run tellraw @s [{"text": "◆ ", "color": "aqua"}, {"translate": "zy.cfg.dot_on", "fallback": "Aim point shown while aiming (useful with a shoulder / tilted camera).", "color": "gray"}]
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.6
