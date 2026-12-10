#> zy:pact/accept
#
# Pacte accepté (/trigger zy.ok set <pacte>) : le joueur fait confiance au ZyoN (zy.trust).
#
# Appelée par : zy:multi/bond/chat, zy:tick
# Scores :
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).
#   zy.req     demande de pacte en attente : identifiant (zy.pid) du demandeur.
#   zy.trust   partenaire de confiance : identifiant du pacte.
#   zy.lbo     lien durable : zy.pid du ZyoN auquel ce joueur est lié.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.

power revoke @s zy:pact
execute unless score @s zy.ok = @s zy.req run return run function zy:pact/rearm
scoreboard players operation @s zy.trust = @s zy.ok
execute unless score @s zy.lbo = @s zy.trust run scoreboard players reset @s zy.lbo
execute if score @s zy.lbo matches 1.. run function zy:multi/bond/sworn
scoreboard players operation #pp zy.tmp = @s zy.ok
scoreboard players reset @s zy.req
tag @s add zy.pactme
tellraw @s ["", {"text": "◆ ", "color": "#60dc60"}, {"translate": "zy.pact.accepted", "fallback": "Pact accepted: this ZyoN can now link you. ", "color": "gray"}, {"translate": "zy.pact.break", "fallback": "[BREAK PACT]", "color": "#ffc040", "clickEvent": {"action": "run_command", "value": "/trigger zy.ok set -1"}, "hoverEvent": {"action": "show_text", "contents": {"translate": "zy.pact.break_hover", "fallback": "Leaves the network now; they will have to ask again"}}}]
execute as @a[tag=zy.z] if score @s zy.pid = #pp zy.tmp at @s run function zy:pact/told_ok
tag @s remove zy.pactme
function zy:pact/rearm
