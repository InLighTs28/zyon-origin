#> zy:multi/hack/steal
#
# Vol : le sceau et son anneau changent de propriétaire (zy.owner) et rejoignent ton réseau.
# Notification n° 133 : « SCEAU PIRATÉ ▸ IL TOURNE SUR TON RÉSEAU »
#
# Appelée par : zy:multi/hack/done
# Scores : zy.id, zy.owner, zy.uid, zy.integ, zy.res, zy.note, zy.msg (définitions dans docs/GLOSSAIRE.md)

scoreboard players operation #hid zy.tmp = @s zy.id
scoreboard players operation @e[tag=zy.hkt] zy.owner = #hid zy.tmp
scoreboard players operation #u zy.tmp = @e[tag=zy.hkt,limit=1] zy.uid
execute as @e[type=minecraft:item_display,tag=zy.ring] if score @s zy.uid = #u zy.tmp run scoreboard players operation @s zy.owner = #hid zy.tmp
scoreboard players set @e[tag=zy.hkt] zy.integ 120
tag @e[tag=zy.hkt] add zy.owned
tag @e[tag=zy.hkt] add zy.mine
scoreboard players add @s zy.res 200
execute at @e[tag=zy.hkt,limit=1] run particle minecraft:electric_spark ~ ~1 ~ 0.4 0.8 0.4 0.4 40 normal
execute at @e[tag=zy.hkt,limit=1] run playsound zy:net.surge player @a ~ ~ ~ 0.8 1.4
scoreboard players set @s zy.note 133
scoreboard players set @s zy.msg 40
