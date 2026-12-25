#> zy:prog/kill_unseen
#
# Un être invisible ou effacé a été tué (progrès caché zy:disc/kill_unseen) : Empreinte de Perception. Le
# progrès est révoqué pour pouvoir resservir.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.pr5     Empreinte n° 5 (Perception) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt5     Empreinte n° 5 (Perception) : traces déjà enregistrées (3 donnent l'Empreinte).

advancement revoke @s only zy:disc/kill_unseen
execute if entity @s[tag=zy.z] if score @s zy.pr5 matches 0 if score @s zy.pt5 matches 1 run function zy:prog/print/tr5
