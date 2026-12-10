#> zy:pact/ask_target
#
# Reçoit la demande de pacte (une seule fois par 5 s) et ouvre la fenêtre ACCEPTER / REFUSER.
#
# Exécutée en tant que le joueur visé.
#
# Appelée par : zy:pact/ask
# Scores :
#   zy.reqt    heure (en ticks de jeu) de la demande, pour la faire expirer.
#   zy.req     demande de pacte en attente : identifiant (zy.pid) du demandeur.
#   zy.ok      /trigger du pacte : un nombre positif accepte, un négatif choisit une option (−3 = lien durable).

# même demande à nouveau dans les 5 s : pas répétée
scoreboard players operation #gd zy.tmp = #gt zy.tmp
scoreboard players operation #gd zy.tmp -= @s zy.reqt
execute if score @s zy.req = #pp zy.tmp if score #gd zy.tmp matches 0..99 run return 0
scoreboard players operation @s zy.req = #pp zy.tmp
scoreboard players operation @s zy.reqt = #gt zy.tmp
scoreboard players set @s zy.ok 0
scoreboard players enable @s zy.ok
execute store result storage zy:m pact.id int 1 run scoreboard players get #pp zy.tmp
function zy:pact/ask_msg with storage zy:m pact
playsound zy:ui.open player @s ~ ~ ~ 0.6 1.4
power revoke @s zy:pact
power grant @s zy:pact
