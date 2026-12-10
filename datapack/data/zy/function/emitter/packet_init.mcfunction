#> zy:emitter/packet_init
#
# Initialise le paquet qui vient d'apparaître : tags, propriétaire, mode, portée, direction.
#
# Exécutée en tant que le paquet (item_display) tout juste invoqué.
#
# Appelée par : zy:emitter/fire
# Scores :
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).
#   zy.pstep   sur un paquet en vol : pas restants avant qu'il s'éteigne.

tag @s add zy.pkt
scoreboard players operation @s zy.owner = #po zy.tmp
scoreboard players operation @s zy.cmode = #pm zy.tmp
scoreboard players operation @s zy.pstep = #pr zy.tmp
tp @s ~ ~ ~ ~ ~
data merge entity @s {billboard:"center",teleport_duration:1,view_range:0.6f,brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.55f,0.55f,0.55f]}}
execute if score @s zy.cmode matches 2 run data modify entity @s item set value {id:"minecraft:tipped_arrow",count:1,components:{"minecraft:custom_model_data":7320,"minecraft:potion_contents":{custom_color:16750120}}}
execute unless score @s zy.cmode matches 2 run data modify entity @s item set value {id:"minecraft:tipped_arrow",count:1,components:{"minecraft:custom_model_data":7320,"minecraft:potion_contents":{custom_color:7598847}}}
