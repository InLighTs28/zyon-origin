#> zy:multi/bond/chat
#
# Bouton [LIEN DURABLE] du chat (/trigger zy.ok set -3) : demande un lien durable au ZyoN.
#
# Appelée par : zy:pact/neg
# Scores :
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).
#   zy.req     demande de pacte en attente : identifiant (zy.pid) du demandeur.
#   zy.lbo     lien durable : zy.pid du ZyoN auquel ce joueur est lié.

# [LIEN DURABLE] dans le chat (/trigger zy.ok set -3)
execute unless score @s zy.req matches 1.. run return run function zy:pact/rearm
scoreboard players operation @s zy.lbo = @s zy.req
scoreboard players operation @s zy.ok = @s zy.req
function zy:pact/accept
