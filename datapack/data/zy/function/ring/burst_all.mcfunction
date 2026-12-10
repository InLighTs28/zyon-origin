#> zy:ring/burst_all
#
# Fait éclater tous les anneaux d'un porteur.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:seal/clear
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.

scoreboard players operation #u zy.tmp = @s zy.uid
execute as @e[type=item_display,tag=zy.ring,tag=!zy.dying] if score @s zy.uid = #u zy.tmp run function zy:ring/burst
