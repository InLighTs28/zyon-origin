#> zy:prog/pearl_check
#
# Quelques secondes plus tard : arrivé à 30 blocs ou plus ? Empreinte de l'Ancre.
#
# Appelée par : zy:prog/detect
# Scores :
#   zy.ept     perle lancée : secondes avant de vérifier la distance parcourue.
#   zy.epx     perle lancée : X de départ.
#   zy.epz     perle lancée : Z de départ.
#   zy.pr7     Empreinte n° 7 (Ancre) : 1 si obtenue. Elle débloque ce sceau.
#   zy.pt7     Empreinte n° 7 (Ancre) : traces déjà enregistrées (3 donnent l'Empreinte).

scoreboard players remove @s zy.ept 1
execute at @s summon minecraft:marker run function zy:util/pos
execute store result score #dx zy.tmp run data get storage zy:m pos[0]
execute store result score #dz zy.tmp run data get storage zy:m pos[2]
scoreboard players operation #dx zy.tmp -= @s zy.epx
scoreboard players operation #dz zy.tmp -= @s zy.epz
scoreboard players operation #dx zy.tmp *= #dx zy.tmp
scoreboard players operation #dz zy.tmp *= #dz zy.tmp
scoreboard players operation #dx zy.tmp += #dz zy.tmp
execute if score #dx zy.tmp matches 900..40000 if score @s zy.pr7 matches 0 if score @s zy.pt7 matches 0 if dimension minecraft:the_nether run function zy:prog/print/tr7
