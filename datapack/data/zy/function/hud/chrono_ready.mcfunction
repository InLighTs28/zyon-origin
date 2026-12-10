#> zy:hud/chrono_ready
#
# Impulsion rechargée : l'anneau extérieur clignote blanc 1 s et un carillon sonne.
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.hrdy    ticks restants de l'annonce « prête ».

# Impulsion rechargée : 1 s d'éclair blanc sur l'anneau extérieur + carillon
scoreboard players set @s zy.hrdy 20
playsound zy:net.confirm player @s ~ ~ ~ 0.5 1.8
