#> zy:link/optb/p3
#
# Même option que link/opt/p3, dans l'autre sens (molette vers le bas).
#
# Appelée par : zy:tune/opt
# Scores :
#   zy.p3      option du réseau, Vie : 0 liée (tu envoies et tu reçois), 1 isolée = sens unique (tu envoies tes blessures, tu ne reçois rien).

scoreboard players remove @s zy.p3 1
execute if score @s zy.p3 matches ..-1 run scoreboard players set @s zy.p3 1
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.5
