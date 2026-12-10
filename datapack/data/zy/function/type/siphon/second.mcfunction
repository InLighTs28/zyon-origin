#> zy:type/siphon/second
#
# Siphon, chaque seconde : la source donne du Flux au ZyoN (selon son ENTRÉE) et le paie : Faiblesse et
# Lenteur pour une créature, Faim pour un joueur. Le surplus à Flux plein s'accumule (zy.ovf).
#
# Exécutée en tant que et à la position de chaque source de Siphon.
#
# Appelée par : zy:core/second
# Scores : zy.i0, zy.sync, zy.given, zy.ct, zy.ctp, zy.food, zy.gain, zy.ovf (définitions dans
# docs/GLOSSAIRE.md)

# en tant que source de Siphon, chaque seconde
function zy:type/siphon/yield
execute if entity @s[tag=zy.resist] run return 0
execute if score @s zy.i0 matches 0 run return 0
# la source paie : Faiblesse et Lenteur pour un être (plus fortes à ENTRÉE pleine), Faim pour un joueur
execute unless entity @s[type=player] if score @s zy.i0 matches 1..3 run effect give @s minecraft:weakness 2 0 true
execute unless entity @s[type=player] if score @s zy.i0 matches 4 run effect give @s minecraft:weakness 2 1 true
execute unless entity @s[type=player] if score @s zy.i0 matches 2..3 run effect give @s minecraft:slowness 2 0 true
execute unless entity @s[type=player] if score @s zy.i0 matches 4 run effect give @s minecraft:slowness 2 1 true
execute if entity @s[type=player] if score @s zy.i0 matches 1..2 run effect give @s minecraft:hunger 2 4 true
execute if entity @s[type=player] if score @s zy.i0 matches 3.. run effect give @s minecraft:hunger 2 9 true
effect give @a[tag=zy.cur,limit=1] minecraft:regeneration 2 0 true
scoreboard players add @a[tag=zy.cur,limit=1] zy.sync 1
execute if score #g zy.tmp matches ..0 run return 0
function zy:prog/siph_res
scoreboard players operation @s zy.given += #g zy.tmp
execute if score #ctype zy.ct matches 2 run scoreboard players operation @a[tag=zy.cur,limit=1] zy.ctp += #g zy.tmp
# te nourrit ; une fois ton Flux plein, le surplus est stocké et devient de l'Absorption (core/second, palier 5+)
execute if score @a[tag=zy.cur,limit=1] zy.food matches ..19 run scoreboard players operation @a[tag=zy.cur,limit=1] zy.gain += #g zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.food matches 20.. run scoreboard players operation @a[tag=zy.cur,limit=1] zy.ovf += #g zy.tmp
particle dust{color:[0.65,0.41,0.94],scale:1.2} ~ ~1 ~ 0.3 0.4 0.3 0 10 normal
execute if score #fat zy.tmp matches 75.. run particle minecraft:smoke ~ ~1 ~ 0.25 0.4 0.25 0.01 3 force
