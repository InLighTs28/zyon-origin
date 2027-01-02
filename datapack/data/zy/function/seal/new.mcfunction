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
#   zy.gv0     sur une source : Flux déjà donné au moment de la pose du sceau (la rupture du Siphon ne compte que la suite).
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.

execute at @s run function zy:seal/measure
tag @s add zy.m
scoreboard players add #uid zy.uid 1
scoreboard players operation @s zy.uid = #uid zy.uid
scoreboard players set @s zy.acc 0
scoreboard players add @s zy.given 0
scoreboard players set @s zy.over 0
function zy:seal/chan
scoreboard players operation @s zy.gv0 = @s zy.given
scoreboard players set @s zy.ten 0
execute if entity @s[type=!player] if data entity @s {PersistenceRequired:0b} run function zy:seal/keep
