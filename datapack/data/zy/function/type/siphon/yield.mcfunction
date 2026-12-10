#> zy:type/siphon/yield
#
# Rendement d'une source, en dixièmes de point de faim par seconde (#g) : plus pour un monstre, beaucoup plus
# pour un colosse, réduit par la fatigue de la source (#fat %). Partagé avec l'affichage du régleur
# (link/val/siphon) : une seule formule pour l'effet et l'affichage.
#
# Exécutée en tant que la source.
#
# Appelée par : zy:link/val/siphon, zy:type/siphon/second
# Scores :
#   zy.mul     multiplicateur de puissance (en dixièmes : 10 = ×1).
#   zy.eff     sur un sceau : efficacité finale = signal corrigé par la résistance magique (zy.mr).
#   zy.a8      augmentation « Siphon haut débit » : rang acheté (0 = non prise).
#   zy.i0      Siphon : débit d'entrée (0 à 4).
#   zy.given   sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder.

# en tant que source de Siphon : #g = Flux qu'elle donne cette seconde (dixièmes de point de faim), fatigue comprise ; #fat = fatigue en %
scoreboard players set #g zy.tmp 3
execute if entity @s[type=#zy:hostile] run scoreboard players set #g zy.tmp 5
execute unless entity @s[type=player] if score #g zy.tmp matches ..4 store success score #atk zy.tmp run attribute @s minecraft:generic.attack_damage base get
execute unless entity @s[type=player] if score #g zy.tmp matches ..4 if score #atk zy.tmp matches 1 run scoreboard players set #g zy.tmp 5
execute if entity @s[type=#zy:colossus] run scoreboard players set #g zy.tmp 10
execute store result score #mhp zy.tmp run attribute @s minecraft:generic.max_health get
execute unless entity @s[type=player] if score #mhp zy.tmp matches 100.. run scoreboard players set #g zy.tmp 10
execute if entity @s[type=player] run scoreboard players set #g zy.tmp 5
# capacité avant fatigue complète : 6 Flux pour un être calme, 15 pour un dangereux, un colosse ou un joueur
scoreboard players set #cap zy.tmp 60
execute if score #g zy.tmp matches 5.. run scoreboard players set #cap zy.tmp 150
scoreboard players operation #g zy.tmp *= @a[tag=zy.cur,limit=1] zy.mul
scoreboard players operation #g zy.tmp *= @s zy.eff
scoreboard players operation #g zy.tmp /= #100 zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.a8 matches 1 run scoreboard players operation #g zy.tmp *= #k5 zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.a8 matches 1 run scoreboard players operation #g zy.tmp /= #k4 zy.tmp
scoreboard players operation #g zy.tmp *= @s zy.i0
scoreboard players operation #g zy.tmp /= #k4 zy.tmp
# fatigue : rendement x (100 - 3/4 de la fatigue en %), donc une source épuisée donne encore un quart
scoreboard players operation #fat zy.tmp = @s zy.given
scoreboard players operation #fat zy.tmp *= #100 zy.tmp
scoreboard players operation #fat zy.tmp /= #cap zy.tmp
execute if score #fat zy.tmp matches 101.. run scoreboard players set #fat zy.tmp 100
execute if score #fat zy.tmp matches ..-1 run scoreboard players set #fat zy.tmp 0
scoreboard players set #yf zy.tmp 400
scoreboard players operation #yf zy.tmp -= #fat zy.tmp
scoreboard players operation #yf zy.tmp -= #fat zy.tmp
scoreboard players operation #yf zy.tmp -= #fat zy.tmp
scoreboard players operation #g zy.tmp *= #yf zy.tmp
# x mul (dixièmes) x rendement (/400) -> dixièmes de point de faim
scoreboard players set #k zy.tmp 4000
scoreboard players operation #g zy.tmp /= #k zy.tmp
