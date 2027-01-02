#> zy:type/momentum/drift
#
# Toutes les demi-secondes : décide d'attirer (#dir 1) ou de repousser (#dir -1) le porteur selon son mode
# (attirer au-delà de 4 m, repousser sous 7 m, laisse entre 3 et 6 m).
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:core/half
# Scores :
#   zy.mm      sur un porteur d'Élan : mode choisi au régleur (0 à 2).
#   zy.a16     augmentation « clef Champ de contention » : rang acheté (0 = non prise).

# en tant que porteur d'Élan avec SORTIE > 0, chaque demi-seconde. Mode (par porteur, OPTION de l'Émetteur) : 0 tirer au-delà de 4 m, 1 pousser sous 7 m,
# 2 laisse : tiré au-delà de 6 m, repoussé sous 3 m (escorter un villageois, tenir un monstre à distance)
scoreboard players set #dir zy.tmp 0
execute if score @s zy.mm matches 0 unless entity @a[tag=zy.cur,limit=1,distance=..4] run scoreboard players set #dir zy.tmp 1
execute if score @s zy.mm matches 1 if entity @a[tag=zy.cur,limit=1,distance=..7] run scoreboard players set #dir zy.tmp -1
execute if score @s zy.mm matches 2 unless entity @a[tag=zy.cur,limit=1,distance=..6] run scoreboard players set #dir zy.tmp 1
execute if score @s zy.mm matches 2 if entity @a[tag=zy.cur,limit=1,distance=..3] run scoreboard players set #dir zy.tmp -1
execute unless score #dir zy.tmp matches 0 run function zy:type/momentum/pull
execute if score @s zy.mm matches 2 if score @a[tag=zy.cur,limit=1] zy.a16 matches 1 as @e[type=!#zy:inert,type=!player,tag=!zy.m,distance=..4] run function zy:util/foe_once
execute if score @s zy.mm matches 2 if score @a[tag=zy.cur,limit=1] zy.a16 matches 1 run effect give @e[type=!#zy:inert,type=!player,tag=zy.foe,tag=!zy.m,distance=..4] minecraft:slowness 1 1 true
execute if score @s zy.mm matches 2 if score @a[tag=zy.cur,limit=1] zy.a16 matches 1 run effect give @e[type=!#zy:inert,type=!player,tag=zy.foe,tag=!zy.m,distance=..4] minecraft:weakness 1 0 true
execute if score @s zy.mm matches 2 if score @a[tag=zy.cur,limit=1] zy.a16 matches 1 if entity @e[type=!#zy:inert,type=!player,tag=zy.foe,tag=!zy.m,distance=..4] run particle minecraft:dust{color:[0.25,0.61,1.0],scale:1.2} ~ ~0.2 ~ 2 0.1 2 0 12 force
