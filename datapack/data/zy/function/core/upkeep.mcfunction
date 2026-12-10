#> zy:core/upkeep
#
# Coût d'entretien du réseau, chaque seconde : chaque sceau coûte du Flux selon son type. Le total s'accumule
# dans zy.cost, que network/flow retire ensuite de la faim.
#
# Appelée par : zy:core/second
# Scores :
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.
#   zy.o5      Perception : débit de sortie (0 à 4).

execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s1]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s2]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s3]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s4]
scoreboard players operation @s zy.cost += #c zy.tmp
# Perception : 0,1 Flux/s par porteur ; rester effacé coûte 0,5 de plus (0,6 Flux/s)
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5]
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s5,scores={zy.o5=1..}]
scoreboard players operation #c zy.tmp *= #k5 zy.tmp
scoreboard players operation @s zy.cost += #c zy.tmp
# Transfusion et Révéler : 0,2 Flux/s par porteur
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s6]
scoreboard players operation @s zy.cost += #c zy.tmp
scoreboard players operation @s zy.cost += #c zy.tmp
execute store result score #c zy.tmp if entity @e[tag=zy.mine,tag=zy.s8]
scoreboard players operation @s zy.cost += #c zy.tmp
scoreboard players operation @s zy.cost += #c zy.tmp
