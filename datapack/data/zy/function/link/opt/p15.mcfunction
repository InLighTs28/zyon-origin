#> zy:link/opt/p15
#
# Option de l'Ancre à la rupture : rappel ou échange de place.
#
# Appelée par : zy:link/opt_do
# Scores :
#   zy.p15     option du réseau, Ancre : 0 rappel, 1 échange.

scoreboard players add @s zy.p15 1
execute if score @s zy.p15 matches 2.. run scoreboard players set @s zy.p15 0
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.8
