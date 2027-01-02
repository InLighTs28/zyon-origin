#> zy:network/cable_step
#
# Un pas de particule du câble, jusqu'au nœud amont (récursif).
#
# Appelée par : zy:network/cable

particle minecraft:dust{color:[0.2,0.45,0.55],scale:0.35} ~ ~ ~ 0 0 0 0 1 force @a[tag=zy.cur,limit=1]
scoreboard players remove #b zy.tmp 1
$execute if score #b zy.tmp matches 1.. unless entity @e[tag=zy.up,distance=..$(e)] positioned ^ ^ ^$(st) run function zy:network/cable_step with storage zy:m ls
