#> zy:type/essence/support
#
# Transfusion posée sur toi-même : c'est toi qui DONNES. Ta réserve est partagée entre tes autres porteurs de
# Transfusion, du plus proche au plus loin.
#
# Appelée par : zy:type/essence/second
# Scores :
#   zy.earm    Transfusion : bonus d'armure appliqué (en points).
#   zy.eatk    Transfusion : bonus d'attaque appliqué.
#   zy.ehp     Transfusion : bonus de PV max appliqué.
#   zy.i6      Transfusion : débit d'entrée (0 à 4).
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.

# tu es toi-même scellé en Transfusion : tu DONNES. Réserve = ta propre statistique x débit du réseau x ton ENTRÉE/4, partagée entre tes
# autres porteurs de Transfusion, les plus proches d'abord, chacun jusqu'à +6 armure / +2 attaque / +6 PV (x son ENTRÉE/4 x efficacité)
execute store result score #pa zy.tmp run attribute @s minecraft:generic.armor get 100
execute store result score #pt zy.tmp run attribute @s minecraft:generic.attack_damage get 100
execute store result score #ph zy.tmp run attribute @s minecraft:generic.max_health get 100
scoreboard players operation #pa zy.tmp -= @s zy.earm
scoreboard players operation #pt zy.tmp -= @s zy.eatk
scoreboard players operation #ph zy.tmp -= @s zy.ehp
# tu ne descends jamais sous 1 cœur de PV max ni sous 1 d'attaque
scoreboard players remove #ph zy.tmp 200
scoreboard players remove #pt zy.tmp 100
scoreboard players operation #pa zy.tmp *= #rate zy.tmp
scoreboard players operation #pa zy.tmp /= #100 zy.tmp
scoreboard players operation #pa zy.tmp *= @s zy.i6
scoreboard players operation #pa zy.tmp /= #k4 zy.tmp
execute if score #pa zy.tmp matches ..-1 run scoreboard players set #pa zy.tmp 0
scoreboard players operation #pt zy.tmp *= #rate zy.tmp
scoreboard players operation #pt zy.tmp /= #100 zy.tmp
scoreboard players operation #pt zy.tmp *= @s zy.i6
scoreboard players operation #pt zy.tmp /= #k4 zy.tmp
execute if score #pt zy.tmp matches ..-1 run scoreboard players set #pt zy.tmp 0
scoreboard players operation #ph zy.tmp *= #rate zy.tmp
scoreboard players operation #ph zy.tmp /= #100 zy.tmp
scoreboard players operation #ph zy.tmp *= @s zy.i6
scoreboard players operation #ph zy.tmp /= #k4 zy.tmp
execute if score #ph zy.tmp matches ..-1 run scoreboard players set #ph zy.tmp 0
execute if score @s zy.tier matches ..5 run scoreboard players set #ph zy.tmp 0
execute unless score @s zy.pr6 matches 1 run scoreboard players set #ph zy.tmp 0
execute as @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur,sort=nearest] run function zy:type/essence/give
function zy:prog/support
