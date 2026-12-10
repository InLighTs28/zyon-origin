#> zy:emitter/fire
#
# Fait apparaître le paquet (un item_display) devant le joueur et lui transmet propriétaire, mode et portée
# via des joueurs factices (#po, #pm, #pr).
#
# Appelée par : zy:emitter/try
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).
#   zy.charge  1 pendant qu'un toucher chargé est armé.

scoreboard players operation #po zy.tmp = @s zy.id
scoreboard players operation #pm zy.tmp = @s zy.cmode
scoreboard players operation #pr zy.tmp = #erng zy.tmp
scoreboard players set @s zy.charge 0
execute anchored eyes positioned ^-0.25 ^-0.15 ^0.6 summon minecraft:item_display run function zy:emitter/packet_init
playsound zy:emitter.fire player @a ~ ~ ~ 0.9 1
function zy:hud/state
