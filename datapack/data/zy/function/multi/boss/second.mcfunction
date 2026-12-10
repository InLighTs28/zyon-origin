#> zy:multi/boss/second
#
# Chaque seconde tant que la Dérive est là : barre de vie, résistance sauf si deux joueurs frappent en 10 s,
# vague de vol de sceaux, fuite si on la laisse seule.
#
# Appelée par : zy:multi/global
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.bft     boss Dérive : ticks de recharge entre deux attaques.

# une fois par seconde tant que la Dérive est sortie
execute unless entity @e[type=minecraft:vex,tag=zy.dboss,limit=1] run return run function zy:multi/boss/missing
scoreboard players set #bmiss zy.ct 0
execute store result bossbar zy:drift value run data get entity @e[type=minecraft:vex,tag=zy.dboss,limit=1] Health
execute at @e[type=minecraft:vex,tag=zy.dboss,limit=1] run bossbar set zy:drift players @a[distance=..96]
execute at @e[type=minecraft:vex,tag=zy.dboss,limit=1] run particle minecraft:reverse_portal ~ ~1.5 ~ 0.6 0.9 0.6 0.05 20 normal
# ne se bat qu'à plusieurs : Résistance IV sauf si 2 joueurs ou plus l'ont frappée dans les 10 dernières secondes
scoreboard players remove @a[scores={zy.bft=1..}] zy.bft 1
execute store result score #nf zy.tmp if entity @a[scores={zy.bft=1..}]
execute if score #nf zy.tmp matches ..1 run effect give @e[type=minecraft:vex,tag=zy.dboss] minecraft:resistance 2 3 true
execute if score #nf zy.tmp matches 2.. run effect clear @e[type=minecraft:vex,tag=zy.dboss] minecraft:resistance
scoreboard players add #bst zy.ct 1
execute if score #bst zy.ct matches 30.. run function zy:multi/boss/wave
execute at @e[type=minecraft:vex,tag=zy.dboss,limit=1] if entity @a[tag=zy.z,distance=..96] run scoreboard players set #bfar zy.ct 0
execute at @e[type=minecraft:vex,tag=zy.dboss,limit=1] unless entity @a[tag=zy.z,distance=..96] run scoreboard players add #bfar zy.ct 1
execute if score #bfar zy.ct matches 60.. run function zy:multi/boss/escape
