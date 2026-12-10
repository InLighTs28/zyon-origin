#> zy:ring/recolor
#
# Recolore tous les anneaux d'un porteur (événement en cours, changement de mode).
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:ev/casc_begin, zy:ev/clear, zy:ev/drift_begin, zy:ev/echo_begin, zy:ev/intr_begin, zy:ev/spike_begin, et 3 autres
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.

scoreboard players operation #u zy.tmp = @s zy.uid
execute as @e[type=item_display,tag=zy.ring,tag=!zy.dying] if score @s zy.uid = #u zy.tmp run function zy:ring/recolor_one
