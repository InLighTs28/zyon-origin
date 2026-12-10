#> zy:network/sleep
#
# Le porteur sort de portée : son sceau s'endort (tag zy.dormant), il ne coûte ni ne rapporte plus.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:core/critical, zy:debug/collapse, zy:network/links
# Scores :
#   zy.dorm    sur un sceau : ticks restants avant le sommeil quand il est trop loin de son ZyoN.
#   zy.over    1 quand le ZyoN est en surcharge (plus de sceaux que son plafond).

tag @s add zy.dormant
tag @s remove zy.mine
scoreboard players set @s zy.dorm 0
scoreboard players set @s zy.over 0
scoreboard players set #mode zy.tmp 2
function zy:ring/recolor
playsound zy:net.down player @a ~ ~ ~ 0.8 1.8
particle minecraft:smoke ~ ~0.3 ~ 0.4 0.1 0.4 0.01 12
function zy:msg/signal_lost
