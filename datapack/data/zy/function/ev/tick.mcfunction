#> zy:ev/tick
#
# Chaque seconde, sur un porteur en événement : particules et compte à rebours ; à zéro, échec.
#
# Exécutée en tant que et à la position du porteur qui a l'événement.
#
# Appelée par : zy:core/pressure
# Scores :
#   zy.evt     sur un sceau : ticks restants de l'événement en cours (Cascade, Dérive, Intrusion…).
#   zy.evp     sur un sceau : phase de l'événement en cours.

scoreboard players remove @s zy.evt 1
execute if entity @s[tag=zy.evspike] run particle minecraft:dust{color:[1.0,0.8,0.2],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force @a[tag=zy.cur,limit=1]
execute if entity @s[tag=zy.evintr] run particle minecraft:dust{color:[1.0,0.2,0.2],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force @a[tag=zy.cur,limit=1]
execute if entity @s[tag=zy.evintr] run playsound zy:ui.blip player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.4 0.6
execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evspike] run function zy:ev/spike_miss
execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evintr] run function zy:ev/intr_fail
execute if entity @s[tag=zy.evdrift] run particle minecraft:dust{color:[0.6,0.4,1.0],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force @a[tag=zy.cur,limit=1]
execute if entity @s[tag=zy.evdrift] if entity @a[tag=zy.cur,limit=1,distance=..6] run scoreboard players add @s zy.evp 1
execute if entity @s[tag=zy.evdrift] if entity @a[tag=zy.cur,limit=1,distance=..6] run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.5 1.5
execute if entity @s[tag=zy.evdrift] if score @s zy.evp matches 5.. run function zy:ev/drift_ok
execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evdrift] run function zy:ev/drift_fail
execute if entity @s[tag=zy.evecho] run particle minecraft:dust{color:[0.25,0.9,0.85],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force @a[tag=zy.cur,limit=1]
execute if entity @s[tag=zy.evecho] run particle minecraft:end_rod ~ ~1.2 ~ 0.3 0.5 0.3 0.01 2 force @a[tag=zy.cur,limit=1]
execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evecho] run function zy:ev/echo_miss
execute if entity @s[tag=zy.evcasc] run particle minecraft:dust{color:[1.0,0.35,0.9],scale:1.2} ~ ~2.4 ~ 0.05 0.6 0.05 0 12 force @a[tag=zy.cur,limit=1]
execute if entity @s[tag=zy.evcasc] run playsound zy:ui.blip player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.4 1.2
execute if score @s zy.evt matches ..0 if entity @s[tag=zy.evcasc] run function zy:ev/casc_fail
