#> zy:type/siphon/release
#
# Rupture du Siphon : le ZyoN reprend une gorgée de ce que la source a déjà donné, la source s'effondre
# (Lenteur, Faiblesse).
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/release
# Scores :
#   zy.given   sur une source de Siphon : Flux déjà donné, pour plafonner ce qu'elle peut céder.
#   zy.gv0     sur une source : Flux déjà donné au moment de la pose du sceau (la rupture du Siphon ne compte que la suite).
#   zy.gain    Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine.

scoreboard players operation #rb zy.tmp = @s zy.given
scoreboard players operation #rb zy.tmp -= @s zy.gv0
execute if score #rb zy.tmp matches ..0 run scoreboard players set #rb zy.tmp 0
scoreboard players operation #rb zy.tmp *= #tn zy.tmp
scoreboard players set #k zy.tmp 40
scoreboard players operation #rb zy.tmp /= #k zy.tmp
execute if score #rb zy.tmp matches 61.. run scoreboard players set #rb zy.tmp 60
scoreboard players operation @a[tag=zy.cur,limit=1] zy.gain += #rb zy.tmp
execute if score #rb zy.tmp matches 10.. run effect give @a[tag=zy.cur,limit=1] minecraft:regeneration 4 1 true
execute if entity @s[type=!player] run effect give @s minecraft:slowness 4 3 true
execute if entity @s[type=!player] run effect give @s minecraft:weakness 4 1 true
execute if entity @s[type=player] run effect give @s minecraft:hunger 4 4 true
function zy:fx/scan/siphon
particle minecraft:dust{color:[0.65,0.41,0.94],scale:1.8} ~ ~1 ~ 0.5 0.7 0.5 0 40 normal
particle minecraft:soul ~ ~1 ~ 0.3 0.6 0.3 0.06 16 normal
execute at @a[tag=zy.cur,limit=1] run particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.6 0.3 0.1 40 normal
playsound minecraft:particle.soul_escape player @a ~ ~ ~ 1.5 0.8
