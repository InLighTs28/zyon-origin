#> zy:core/oath_end
#
# Fin du Serment : tous les sceaux se brisent, coût de 15 Flux et verrou de 60 s (30 s avec l'augmentation
# Serment stable).
#
# Appelée par : zy:core/tick
# Scores :
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.
#   zy.lock    verrou de surcharge : ticks pendant lesquels poser un sceau est interdit.
#   zy.a13     augmentation « Serment stable » : rang acheté (0 = non prise).

execute as @e[tag=zy.mine,tag=!zy.cur] at @s run function zy:seal/release
execute as @e[tag=zy.mine] run function zy:seal/clear
function zy:type/essence/clean
scoreboard players add @s zy.cost 150
scoreboard players set @s zy.lock 1200
execute if score @s zy.a13 matches 1 run scoreboard players set @s zy.lock 600
playsound zy:net.burst player @a ~ ~ ~ 1 0.7
particle minecraft:sonic_boom ~ ~1 ~ 0 0 0 0 1 normal
function zy:msg/oath_end
