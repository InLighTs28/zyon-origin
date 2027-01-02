#> zy:core/signature
#
# Signature hostile : un monstre à moins de 24 blocs « verrouille » le réseau, puis le prochain verrou est
# tiré au hasard entre 90 et 150 s (240-360 s avec le Brouilleur).
#
# Appelée par : zy:core/pressure
# Scores :
#   zy.sigt    sur un sceau : ticks avant le prochain incident de signal (tirage aléatoire 90 à 150).
#   zy.a2      augmentation « Brouilleur » : rang acheté (0 = non prise).

# un hostile à moins de 24 blocs s'accroche au réseau : prochain accrochage dans 90 à 150 s (Brouilleur : 240 à 360 s)
execute store result score @s zy.sigt run random value 90..150
execute if score @s zy.a2 matches 1 store result score @s zy.sigt run random value 240..360
execute as @e[type=!#zy:inert,type=!player,distance=..24] run function zy:util/foe_once
execute as @e[type=!#zy:inert,type=!player,tag=zy.foe,distance=..24,sort=random,limit=1] run function zy:core/signature_lock
