#> zy:emitter/packet_step
#
# Un pas de 0,5 bloc : disparaît contre un bloc solide ; s'arrête sur un être vivant.
#
# Appelée par : zy:emitter/packet_tick
# Scores :
#   zy.pstep   sur un paquet en vol : pas restants avant qu'il s'éteigne.
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

tp @s ^ ^ ^0.5
scoreboard players remove @s zy.pstep 1
execute at @s unless block ~ ~ ~ #zy:packet_pass run return run function zy:emitter/packet_fizzle
scoreboard players operation #po zy.tmp = @s zy.owner
execute at @s positioned ~-0.5 ~-0.5 ~-0.5 as @e[dx=0,dy=0,dz=0,type=!#zy:inert,tag=!zy.pkt] if data entity @s Health unless score @s zy.id = #po zy.tmp unless entity @s[gamemode=spectator] run tag @s add zy.pcand
execute if entity @e[tag=zy.pcand,limit=1] at @s run return run function zy:emitter/packet_hit
execute if score @s zy.pstep matches ..0 at @s run function zy:emitter/packet_fizzle
