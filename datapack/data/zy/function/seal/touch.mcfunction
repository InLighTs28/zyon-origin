#> zy:seal/touch
#
# Main chargée qui touche un être : réussit un événement réseau s'il y en a un, sinon pose (charge de sceau)
# ou brise (charge de rupture).
#
# Exécutée en tant que le ZyoN ; la cible porte le tag zy.tgt.
#
# Appelée par : pouvoir place, pouvoir touch, pouvoir touch_through, zy:aim/shatter, zy:emitter/apply
# Scores :
#   zy.charge  1 pendant qu'un toucher chargé est armé.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).

execute unless score @s zy.charge matches 1.. run return run tag @e[tag=zy.tgt] remove zy.tgt
scoreboard players set @s zy.charge 0
scoreboard players set #evdone zy.tmp 0
tag @s add zy.cur
execute if entity @e[tag=zy.tgt,tag=zy.evintr,limit=1] run function zy:ev/intr_ok
execute if entity @e[tag=zy.tgt,tag=zy.evspike,limit=1] if score @s zy.cmode matches 1 run function zy:ev/spike_ok
execute if entity @e[tag=zy.tgt,tag=zy.evecho,limit=1] if entity @s[tag=zy.viapkt] run function zy:ev/echo_ok
execute if entity @e[tag=zy.tgt,tag=zy.evcasc,limit=1] run function zy:ev/casc_hit
tag @s remove zy.cur
execute if score #evdone zy.tmp matches 1 run scoreboard players set @s zy.cmode 0
execute if score @s zy.cmode matches 1 run function zy:seal/place
execute if score @s zy.cmode matches 2 run function zy:seal/shatter
scoreboard players set @s zy.cmode 0
tag @e[tag=zy.tgt] remove zy.tgt
function zy:hud/state
