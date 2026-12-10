#> zy:pact/ask_msg
#
# Message de demande de pacte avec boutons cliquables. Macro : identifiant du pacte.
#
# Appelée par : zy:pact/ask_target
# Scores :
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).

$tellraw @s ["", {"text": "\n◆ ", "color": "#5ae6ff"}, {"selector": "@a[tag=zy.cur,limit=1]", "color": "white"}, {"translate": "zy.pact.ask", "fallback": " wants to link you to their network (shared wounds and effects, pull, stats…). ", "color": "gray"}, "\n", {"translate": "zy.pact.accept", "fallback": "[ACCEPT]", "color": "green", "bold": true, "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set $(id)"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "zy.pact.accept_hover", "fallback": "This ZyoN may seal you until you break the pact"}}}, "   ", {"translate": "zy.mp.bond.btn", "fallback": "[LASTING BOND]", "color": "#a569f0", "bold": true, "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set -3"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "zy.mp.bond.hover", "fallback": "Accept and stay a bearer for good: a little of the network's Resonance flows into you."}}}, "   ", {"translate": "zy.pact.refuse", "fallback": "[REFUSE]", "color": "red", "bold": true, "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set -2"}}]
