#> zy:hud/chrono/event
#
# Arc haut-droit : temps restant de l'événement réseau en cours. Renvoie 1 s'il y a quelque chose à afficher
# (« return 1 »), 0 sinon : l'appelant le lit avec « execute store result ».
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).

scoreboard players set #ct zy.tmp 0
execute as @e[tag=zy.owned,scores={zy.evt=1..}] run scoreboard players operation #ct zy.tmp > @s zy.evt
execute unless score #ct zy.tmp matches 1.. run return 0
scoreboard players set #cm zy.tmp 10
execute if entity @e[tag=zy.owned,tag=zy.evcasc,scores={zy.evt=1..},limit=1] run scoreboard players set #cm zy.tmp 15
scoreboard players set #cn zy.tmp 20
scoreboard players set #cr zy.tmp 0
scoreboard players set #cc zy.tmp 9
execute if entity @e[tag=zy.owned,tag=zy.evintr,scores={zy.evt=1..},limit=1] run scoreboard players set #cc zy.tmp 10
scoreboard players set #cu zy.tmp 0
execute if score #ct zy.tmp matches ..3 run scoreboard players set #cu zy.tmp 1
scoreboard players set #ck zy.tmp 0
function zy:hud/chrono/enc
return 1
