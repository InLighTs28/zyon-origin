#> zy:network/flow_link
#
# Impulsions d'un lien : trouve le nœud amont et la distance.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:network/flow
# Scores :
#   zy.hop     sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).

tag @s add zy.self
execute if entity @s[tag=zy.viarel] run tag @e[tag=zy.owned,tag=zy.s2,tag=!zy.self,tag=!zy.dormant,sort=nearest,limit=1] add zy.up
scoreboard players operation #h zy.tmp = @s zy.hop
scoreboard players remove #h zy.tmp 1
execute store result storage zy:m c.h int 1 run scoreboard players get #h zy.tmp
execute unless entity @e[tag=zy.up,limit=1] run function zy:network/cable_up with storage zy:m c
execute unless entity @e[tag=zy.up,limit=1] run tag @a[tag=zy.cur] add zy.up
function zy:network/flow_col
function zy:network/step_len
scoreboard players set #b zy.tmp 42
scoreboard players set #s zy.tmp 800
execute positioned ~ ~0.15 ~ facing entity @e[tag=zy.up,limit=1,sort=nearest] feet positioned ^ ^ ^0.5 run function zy:network/flow_step with storage zy:m ls
tag @e[tag=zy.up] remove zy.up
tag @s remove zy.self
