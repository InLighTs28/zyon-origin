#> zy:link/opt/p12
#
# Option du Relais : portée relayée à 50, 75 ou 100 %.
#
# Appelée par : zy:link/opt_do
# Scores :
#   zy.p12     option du réseau, portée du Relais : 0 50 %, 1 75 %, 2 100 %.

scoreboard players add @s zy.p12 1
execute if score @s zy.p12 matches 3.. run scoreboard players set @s zy.p12 0
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.8
