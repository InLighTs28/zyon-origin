#> zy:ev/casc_hit
#
# Un des porteurs de la Cascade est touché ; si c'était le dernier, réussite.
#
# Appelée par : zy:seal/touch

scoreboard players set #evdone zy.tmp 1
execute as @e[tag=zy.tgt,limit=1] run function zy:ev/clear
execute as @e[tag=zy.tgt,limit=1] at @s run particle minecraft:dust{color:[1.0,0.35,0.9],scale:1.2} ~ ~1 ~ 0.4 0.8 0.4 0 30 normal
playsound zy:ui.select player @s ~ ~ ~ 0.6 1.3
execute unless entity @e[tag=zy.owned,tag=zy.evcasc,limit=1] run function zy:ev/casc_ok
