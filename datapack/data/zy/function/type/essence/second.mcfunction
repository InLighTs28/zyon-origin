#> zy:type/essence/second
#
# Transfusion, chaque seconde, à somme nulle : ce qu'un être gagne, un autre le perd. Calcule ce que tu gagnes
# (#ta armure, #tt attaque, #th PV max, en centièmes ; négatif si tu donnes) puis l'applique.
#
# Exécutée en tant que le ZyoN.
#
# Appelée par : zy:core/second
# Scores :
#   zy.esskeep Transfusion : ticks restants des bonus gardés après le retrait du sceau.
#   zy.earm    Transfusion : bonus d'armure appliqué (en points).
#   zy.eatk    Transfusion : bonus d'attaque appliqué.
#   zy.ehp     Transfusion : bonus de PV max appliqué.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.

# en tant que ZyoN, chaque seconde. La Transfusion est à somme nulle : ce qu'un être gagne, un autre le perd.
# #ta / #tt / #th = ce que tu gagnes (centièmes d'armure / d'attaque / de PV max ; négatif quand tu donnes).
attribute @s minecraft:generic.movement_speed modifier remove zy:essence_speed
execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur]
execute if score #n zy.tmp matches 0 if score @s zy.esskeep matches ..0 run return run function zy:type/essence/clean
execute if score #n zy.tmp matches 0 run return 0
scoreboard players set #ta zy.tmp 0
scoreboard players set #tt zy.tmp 0
scoreboard players set #th zy.tmp 0
execute if entity @s[tag=zy.s6] run function zy:type/essence/support
execute unless entity @s[tag=zy.s6] run function zy:type/essence/drain
execute unless score #ta zy.tmp = @s zy.earm run function zy:type/essence/update/arm
execute unless score #tt zy.tmp = @s zy.eatk run function zy:type/essence/update/atk
execute unless score #th zy.tmp = @s zy.ehp run function zy:type/essence/update/hp
execute if score @s zy.tier matches 7.. if score @s zy.pr6 matches 1 if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:fireproof] run effect give @s minecraft:fire_resistance 2 0 true
execute if score @s zy.tier matches 7.. if score @s zy.pr6 matches 1 if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:aquatic] run effect give @s minecraft:water_breathing 2 0 true
execute if score @s zy.tier matches 7.. if score @s zy.pr6 matches 1 if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:aquatic] run effect give @s minecraft:dolphins_grace 2 0 true
execute if score @s zy.tier matches 7.. if score @s zy.pr6 matches 1 if entity @e[tag=zy.mine,tag=zy.s6,type=#zy:flying] unless predicate zy:sneaking run effect give @s minecraft:slow_falling 2 0 true
