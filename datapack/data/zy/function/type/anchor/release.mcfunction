#> zy:type/anchor/release
#
# Rupture de l'Ancre : le porteur est rappelé devant toi, ou échange sa place avec toi (option, palier 7 et
# Empreinte).
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:seal/release
# Scores :
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr7     Empreinte n° 7 (Ancre) : 1 si obtenue. Elle débloque ce sceau.
#   zy.p15     option du réseau, Ancre : 0 rappel, 1 échange.
#   zy.tpk     réaction Ancre : 1 quand la position de l'entité est mémorisée.

execute if entity @s[tag=zy.cur] run return run function zy:type/anchor/self
advancement grant @a[tag=zy.cur,limit=1] only zy:zyon/anchor
scoreboard players add @a[tag=zy.cur,limit=1] zy.cost 30
function zy:fx/scan/anchor
execute as @e[distance=..4,type=!#zy:inert,type=!player,tag=!zy.m] run function zy:util/foe
execute as @e[distance=..4,type=!#zy:inert,type=!player,tag=!zy.m,tag=zy.foe] at @s run effect give @s minecraft:slowness 3 3 true
particle minecraft:dust{color:[0.91,0.31,0.91],scale:1.8} ~ ~1 ~ 1 0.6 1 0 50 normal
tag @s add zy.ancA
execute if score @a[tag=zy.cur,limit=1] zy.tier matches 7.. if score @a[tag=zy.cur,limit=1] zy.pr7 matches 1 if score @a[tag=zy.cur,limit=1] zy.p15 matches 1 as @e[tag=zy.mine,tag=zy.s7,tag=!zy.ancA,tag=!zy.cur,limit=1,sort=nearest] run tag @s add zy.ancB
execute if entity @e[tag=zy.ancB,limit=1] run function zy:type/anchor/swap
execute unless entity @e[tag=zy.ancB,limit=1] at @a[tag=zy.cur,limit=1] rotated ~ 0 positioned ^ ^ ^1.5 run tp @s ~ ~ ~
particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.6 0.4 0.05 40 normal
playsound zy:net.warp player @a ~ ~ ~ 1 0.6
tag @s remove zy.ancA
tag @e[tag=zy.ancB] remove zy.ancB
scoreboard players reset @s zy.tpk
