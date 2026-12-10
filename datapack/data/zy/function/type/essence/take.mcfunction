#> zy:type/essence/take
#
# Part cédée par un porteur : statistique × efficacité × ENTRÉE/4 × débit, sans dépasser ce qu'il reste du
# plafond. Ce qu'il donne déjà est rajouté pour lire sa vraie valeur.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:type/essence/drain
# Scores :
#   zy.xs      sur un porteur de Transfusion : son modificateur, en centièmes (négatif = il perd).
#   zy.xg      sur un porteur de Transfusion : gain en cours à reverser au ZyoN.
#   zy.eff     sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
#   zy.i6      Transfusion : débit d'entrée (0 à 4).

# en tant que porteur qui donne : part = sa statistique x efficacité x ENTRÉE/4 x débit du réseau, jamais plus que ce qui reste sous ton plafond
scoreboard players set #x zy.tmp 0
execute if score @s zy.xs matches 0 store result score #x zy.tmp run attribute @s minecraft:generic.armor get 100
execute if score @s zy.xs matches 1 store result score #x zy.tmp run attribute @s minecraft:generic.attack_damage get 100
execute if score @s zy.xs matches 2 store result score #x zy.tmp run attribute @s minecraft:generic.max_health get 100
# ce qu'il donne déjà fait partie de sa vraie statistique
scoreboard players operation #x zy.tmp -= @s zy.xg
execute if score #x zy.tmp matches ..0 run scoreboard players set #x zy.tmp 0
scoreboard players operation #x zy.tmp *= @s zy.eff
scoreboard players operation #x zy.tmp /= #100 zy.tmp
scoreboard players operation #x zy.tmp *= @s zy.i6
scoreboard players operation #x zy.tmp /= #k4 zy.tmp
scoreboard players operation #x zy.tmp *= #rate zy.tmp
scoreboard players operation #x zy.tmp /= #100 zy.tmp
execute if score @s zy.xs matches 0 if score #x zy.tmp > #ba zy.tmp run scoreboard players operation #x zy.tmp = #ba zy.tmp
execute if score @s zy.xs matches 0 run scoreboard players operation #ba zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 0 run scoreboard players operation #ta zy.tmp += #x zy.tmp
execute if score @s zy.xs matches 1 if score #x zy.tmp > #bt zy.tmp run scoreboard players operation #x zy.tmp = #bt zy.tmp
execute if score @s zy.xs matches 1 run scoreboard players operation #bt zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 1 run scoreboard players operation #tt zy.tmp += #x zy.tmp
execute if score @s zy.xs matches 2 if score #x zy.tmp > #bh zy.tmp run scoreboard players operation #x zy.tmp = #bh zy.tmp
execute if score @s zy.xs matches 2 run scoreboard players operation #bh zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 2 run scoreboard players operation #th zy.tmp += #x zy.tmp
scoreboard players set #new zy.tmp 0
scoreboard players operation #new zy.tmp -= #x zy.tmp
execute unless score #new zy.tmp = @s zy.xg run function zy:type/essence/bset
execute if score #x zy.tmp matches 1.. run particle dust{color:[1.0,0.78,0.22],scale:0.7} ~ ~1 ~ 0.3 0.4 0.3 0 2 force
