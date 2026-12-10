#> zy:emitter/packet_fizzle
#
# Le paquet s'éteint (portée atteinte ou bloc) : particules et disparition.
#
# Appelée par : zy:emitter/packet_step

particle minecraft:dust{color:[0.65,0.41,0.94],scale:0.8} ~ ~ ~ 0.15 0.15 0.15 0 8
playsound zy:ui.drop player @a ~ ~ ~ 0.5 1.6
tag @s remove zy.pkt
kill @s
