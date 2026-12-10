#> zy:type/perception/ghost
#
# Premier passage en mode effacé : accorde le pouvoir zy:erased.
#
# Appelée par : zy:type/perception/erase

tag @s add zy.ghosted
power grant @s zy:erased
playsound zy:net.down player @a ~ ~ ~ 0.6 2
particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.6 0.3 0.02 30 normal
