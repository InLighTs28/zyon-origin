#> zy:type/momentum/pull
#
# Pousse le porteur vers le ZyoN ou à l'opposé, sans dégât ni agressivité. Créature : on pose un marqueur à 1
# bloc dans la direction du ZyoN pour obtenir un vecteur, puis on écrit Motion. Joueur : Motion ne marche pas,
# on pose un tag lu par le pouvoir zy:momentum_drift (apoli:add_velocity).
#
# Appelée par : zy:type/momentum/drift
# Scores :
#   zy.o3      Élan : débit de sortie (0 à 4).

# pousse vers le ZyoN (#dir 1) ou l'éloigne (#dir -1), force = SORTIE (1 à 4 = 25 à 100 %). Sans dégât, sans animation de blessure, sans attirer l'agressivité.
execute if entity @s[tag=zy.glide] run return 0
execute if entity @s[type=player] if score #dir zy.tmp matches 1 run function zy:type/momentum/tag_pull
execute if entity @s[type=player] if score #dir zy.tmp matches -1 run function zy:type/momentum/tag_push
particle dust{color:[0.25,0.61,1.00],scale:0.9} ~ ~1 ~ 0.3 0.5 0.3 0 5 normal
execute if entity @s[type=player] run return 0
execute facing entity @a[tag=zy.cur,limit=1] feet run summon minecraft:marker ^ ^ ^1 {Tags:["zy.vec"]}
execute store result score #x0 zy.tmp run data get entity @s Pos[0] 1000
execute store result score #z0 zy.tmp run data get entity @s Pos[2] 1000
execute store result score #x1 zy.tmp run data get entity @e[type=marker,tag=zy.vec,limit=1] Pos[0] 1000
execute store result score #z1 zy.tmp run data get entity @e[type=marker,tag=zy.vec,limit=1] Pos[2] 1000
kill @e[type=marker,tag=zy.vec]
scoreboard players operation #x1 zy.tmp -= #x0 zy.tmp
scoreboard players operation #z1 zy.tmp -= #z0 zy.tmp
scoreboard players operation #x1 zy.tmp *= #dir zy.tmp
scoreboard players operation #z1 zy.tmp *= #dir zy.tmp
scoreboard players operation #x1 zy.tmp *= @s zy.o3
scoreboard players operation #z1 zy.tmp *= @s zy.o3
# SORTIE 4 = environ 0,35 bloc par tick, amorti en quelques ticks par le frottement du sol : une dérive régulière d'environ 1,5 bloc par seconde
execute store result entity @s Motion[0] double 0.0000875 run scoreboard players get #x1 zy.tmp
execute store result entity @s Motion[2] double 0.0000875 run scoreboard players get #z1 zy.tmp
