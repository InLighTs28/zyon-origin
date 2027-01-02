#> zy:pact/sealed_msg
#
# Prévient un joueur qu'il vient d'être scellé, avec le bouton pour rompre.
#
# Appelée par : zy:seal/apply
# Scores :
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).
#   zy.pkm     sur un joueur scellé : ZyoN dont il a déjà vu le message de pacte.
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

scoreboard players enable @s zy.ok
execute if score @s zy.pkm = #o zy.tmp run return 0
scoreboard players operation @s zy.pkm = #o zy.tmp
execute unless score #pvp zy.cfg matches 1 run tellraw @s ["", {"text": "◆ ", "color": "#5ae6ff"}, {"selector": "@a[tag=zy.cur,limit=1]", "color": "white"}, {"translate": "zy.pact.sealed", "fallback": " linked you to their network. ", "color": "gray"}, {"translate": "zy.pact.break", "fallback": "[BREAK PACT]", "color": "#ffc040", "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set -1"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "zy.pact.break_hover", "fallback": "Leaves the network now; they will have to ask again"}}}]
execute if score #pvp zy.cfg matches 1 run tellraw @s ["", {"text": "◆ ", "color": "#5ae6ff"}, {"selector": "@a[tag=zy.cur,limit=1]", "color": "white"}, {"translate": "zy.pact.sealed", "fallback": " linked you to their network. ", "color": "gray"}]
