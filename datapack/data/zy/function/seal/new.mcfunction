#> zy:seal/new
#
# Premier sceau sur cet être : le mesure, lui donne le tag zy.m et un identifiant unique zy.uid.
#
# Appelée par : zy:seal/apply
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
#   zy.acc     accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.
#   zy.given   sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder.
#   zy.over    1 quand le ZyoN est en surcharge (plus de sceaux que son plafond).

execute at @s run function zy:seal/measure
tag @s add zy.m
scoreboard players add #uid zy.uid 1
scoreboard players operation @s zy.uid = #uid zy.uid
scoreboard players set @s zy.acc 0
scoreboard players set @s zy.given 0
scoreboard players set @s zy.over 0
