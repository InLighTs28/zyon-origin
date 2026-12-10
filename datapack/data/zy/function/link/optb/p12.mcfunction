#> zy:link/optb/p12
#
# Même option que link/opt/p12, dans l'autre sens (molette vers le bas).
#
# Appelée par : zy:tune/opt
# Scores :
#   zy.p12     option du réseau, portée du Relais : 0 50 %, 1 75 %, 2 100 %.

scoreboard players remove @s zy.p12 1
execute if score @s zy.p12 matches ..-1 run scoreboard players set @s zy.p12 2
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
