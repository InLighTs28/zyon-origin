#> zy:link/opt/p16
#
# Verrou de surcharge : autorisée (un 4e sceau sur un être explose) ou bloquée (3 maximum).
#
# Appelée par : zy:link/opt_do, zy:tune/down, zy:tune/up
# Scores :
#   zy.p16     verrou de surcharge : 1 interdit de dépasser le plafond.

scoreboard players add @s zy.p16 1
execute if score @s zy.p16 matches 2.. run scoreboard players set @s zy.p16 0
playsound zy:net.anchor player @s ~ ~ ~ 0.5 1.6
