#> zy:type/momentum/take
#
# Part de vitesse cédée par un porteur, sans dépasser ce qu'il reste à prendre.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:type/momentum/second
# Scores :
#   zy.mg      sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN.
#   zy.eff     sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
#   zy.i3      Élan : débit d'entrée (0 à 4).

scoreboard players set #x zy.tmp 0
execute store result score #x zy.tmp run attribute @s minecraft:generic.movement_speed get 10000
scoreboard players operation #x zy.tmp += @s zy.mg
scoreboard players set #k zy.tmp 30
scoreboard players operation #x zy.tmp *= #k zy.tmp
scoreboard players operation #x zy.tmp /= #100 zy.tmp
scoreboard players operation #x zy.tmp *= @s zy.eff
scoreboard players operation #x zy.tmp /= #100 zy.tmp
scoreboard players operation #x zy.tmp *= @s zy.i3
scoreboard players operation #x zy.tmp /= #k4 zy.tmp
execute if entity @s[tag=zy.glide] run scoreboard players set #x zy.tmp 0
execute if entity @s[tag=zy.resist] run scoreboard players set #x zy.tmp 0
execute if score #x zy.tmp > #bs zy.tmp run scoreboard players operation #x zy.tmp = #bs zy.tmp
scoreboard players operation #bs zy.tmp -= #x zy.tmp
scoreboard players operation #ms zy.tmp += #x zy.tmp
execute unless score #x zy.tmp = @s zy.mg run function zy:type/momentum/drain
