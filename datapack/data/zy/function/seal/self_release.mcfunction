#> zy:seal/self_release
#
# Un porteur se libère lui-même (trigger) : son sceau tombe.
#
# Appelée par : zy:pact/revoke
# Scores :
#   zy.leave   demande de détachement d'un sceau par son porteur (seal/self_release).

scoreboard players set @s zy.leave 0
particle minecraft:dust{color:[0.65,0.41,0.94],scale:1.4} ~ ~1 ~ 0.4 0.6 0.4 0 30 normal
playsound zy:seal.dissolve player @a ~ ~ ~ 0.8 1.3
function zy:seal/clear
