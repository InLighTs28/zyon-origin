#> zy:pact/neg
#
# Valeurs négatives de /trigger zy.ok : -1 rompre le pacte, -2 refuser, -3 lien durable.
#
# Appelée par : zy:tick
# Scores :
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).

power revoke @s zy:pact
execute if score @s zy.ok matches -3 run return run function zy:multi/bond/chat
execute if score @s zy.ok matches -2 run function zy:pact/refuse
execute if score @s zy.ok matches -1 run function zy:pact/revoke
function zy:pact/rearm
