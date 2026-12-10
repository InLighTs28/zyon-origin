#> zy:emitter/packet_hit
#
# Le paquet a touché un être : le désigne comme cible et prévient le ZyoN qui l'a tiré.
#
# Appelée par : zy:emitter/packet_step
# Scores :
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

tag @e[tag=zy.pcand,sort=nearest,limit=1] add zy.ptgt
tag @e[tag=zy.pcand] remove zy.pcand
scoreboard players operation #po zy.tmp = @s zy.owner
scoreboard players operation #pm zy.tmp = @s zy.cmode
execute as @a[tag=zy.z] if score @s zy.id = #po zy.tmp run function zy:emitter/owner_hit
particle minecraft:flash ~ ~ ~ 0 0 0 0 1
playsound zy:emitter.hit player @a ~ ~ ~ 0.9 1
tag @s remove zy.pkt
kill @s
