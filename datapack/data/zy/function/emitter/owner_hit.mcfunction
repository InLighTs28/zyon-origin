#> zy:emitter/owner_hit
#
# Prévient le tireur : sa main est rechargée pour 2 ticks pour que le pouvoir zy:emitter_hit pose le sceau à
# distance.
#
# Appelée par : zy:emitter/packet_hit
# Scores :
#   zy.ehit    1 quand un paquet a touché, posé par le pouvoir zy:emitter.
#   zy.charge  1 pendant qu'un toucher chargé est armé.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).

# le pouvoir Apoli zy:emitter_hit applique ensuite le sceau (il peut monter des anneaux sur les joueurs)
scoreboard players set @s zy.ehit 1
scoreboard players set @s zy.charge 2
scoreboard players operation @s zy.cmode = #pm zy.tmp
