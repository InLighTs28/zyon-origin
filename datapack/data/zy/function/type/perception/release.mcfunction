#> zy:type/perception/release
#
# Rupture d'une Perception : l'être brille 10 s et est aveuglé 2 s.
#
# Appelée par : zy:seal/release

effect clear @s minecraft:invisibility
effect give @s minecraft:glowing 10 0 true
effect give @s minecraft:blindness 2 0 true
particle dust{color:[0.25,0.91,0.91],scale:1.6} ~ ~1 ~ 0.4 0.7 0.4 0 30 normal
