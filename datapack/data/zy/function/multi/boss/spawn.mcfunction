#> zy:multi/boss/spawn
#
# La Dérive prend forme près d'un ZyoN : PV 60 + 40 par ZyoN en ligne (400 max).
#
# Appelée par : zy:admin/drift_start, zy:ev/start
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.bft     boss Dérive : ticks de recharge entre deux attaques.

# sur un ZyoN : la Dérive prend forme (60 PV + 40 par ZyoN en ligne, 400 au plus)
scoreboard players set #boss zy.ct 1
scoreboard players set #bst zy.ct 0
scoreboard players set #bfar zy.ct 0
scoreboard players set #bmiss zy.ct 0
scoreboard players set #bcd zy.ct 1800
tag @a remove zy.bfight
scoreboard players reset * zy.bft
execute store result score #nz zy.tmp if entity @a[tag=zy.z]
scoreboard players set #bhp zy.ct 40
scoreboard players operation #bhp zy.ct *= #nz zy.tmp
scoreboard players add #bhp zy.ct 60
execute if score #bhp zy.ct matches 401.. run scoreboard players set #bhp zy.ct 400
execute store result storage zy:m boss.hp int 1 run scoreboard players get #bhp zy.ct
execute positioned ~ ~3 ~ run function zy:multi/boss/summon with storage zy:m boss
execute positioned ~ ~3 ~ run particle minecraft:reverse_portal ~ ~ ~ 1 1.5 1 0.3 200 normal
execute as @a[tag=zy.z,distance=..64] run function zy:multi/boss/steal
execute as @a[tag=zy.z] at @s run function zy:multi/boss/rise_msg
