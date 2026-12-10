#> zy:link/opt/p6
#
# Option de l'Altération : partager les effets néfastes, bénéfiques ou tous.
#
# Appelée par : zy:link/opt_do
# Scores :
#   zy.p6      option du réseau, Altération : 0 néfastes, 1 bénéfiques, 2 tous les effets.

scoreboard players add @s zy.p6 1
execute if score @s zy.p6 matches 3.. run scoreboard players set @s zy.p6 0
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.8
