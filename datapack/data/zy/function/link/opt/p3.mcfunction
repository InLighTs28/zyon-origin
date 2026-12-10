#> zy:link/opt/p3
#
# Option de la Vie : toi lié au partage des blessures (envoi et réception), ou isolé (envoi seul).
#
# Appelée par : zy:link/opt_do
# Scores :
#   zy.p3      option du réseau, Vie : 0 liée (tu envoies et tu reçois), 1 isolée = sens unique (tu envoies tes blessures, tu ne reçois rien).

scoreboard players add @s zy.p3 1
execute if score @s zy.p3 matches 2.. run scoreboard players set @s zy.p3 0
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.8
