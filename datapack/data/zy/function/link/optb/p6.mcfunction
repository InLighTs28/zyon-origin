#> zy:link/optb/p6
#
# Même option que link/opt/p6, dans l'autre sens (molette vers le bas).
#
# Appelée par : zy:tune/opt
# Scores :
#   zy.p6      option du réseau, Altération : 0 néfastes, 1 bénéfiques, 2 tous les effets.

scoreboard players remove @s zy.p6 1
execute if score @s zy.p6 matches ..-1 run scoreboard players set @s zy.p6 2
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
