#> zy:link/optb/p15
#
# Même option que link/opt/p15, dans l'autre sens (molette vers le bas).
#
# Appelée par : zy:tune/opt
# Scores :
#   zy.p15     option du réseau, Ancre : 0 rappel, 1 échange.

scoreboard players remove @s zy.p15 1
execute if score @s zy.p15 matches ..-1 run scoreboard players set @s zy.p15 1
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
