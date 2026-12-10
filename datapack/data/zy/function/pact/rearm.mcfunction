#> zy:pact/rearm
#
# Remet le trigger zy.ok à zéro et l'autorise de nouveau (un trigger se désactive après usage).
#
# Appelée par : zy:multi/bond/chat, zy:pact/accept, zy:pact/neg
# Scores :
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).

scoreboard players set @s zy.ok 0
scoreboard players enable @s zy.ok
