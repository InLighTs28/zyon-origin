#> zy:type/siphon/overflow
#
# 3 Flux de surplus à faim pleine : bouclier d'Absorption (palier 5+), et clef Surcharge.
#
# Appelée par : zy:core/second
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.ovf     Flux de trop accumulé à barre pleine. À 30, le Siphon déborde (type/siphon/overflow).
#   zy.a17     augmentation « clef Surcharge » : rang acheté (0 = non prise).

# en tant que ZyoN : 3 Flux de surplus siphonnés à faim pleine = un bouclier (Absorption I dès le palier 5, II au palier 7, 30 s)
execute if score @s zy.tier matches 5..6 run effect give @s minecraft:absorption 30 0 true
execute if score @s zy.tier matches 7.. run effect give @s minecraft:absorption 30 1 true
execute if score @s zy.tier matches 5.. run playsound zy:net.confirm player @s ~ ~ ~ 0.5 1.6
execute if score @s zy.tier matches 5.. run particle minecraft:wax_on ~ ~1 ~ 0.4 0.6 0.4 0.5 12 normal
scoreboard players set @s zy.ovf 0
execute if score @s zy.a17 matches 1 run function zy:prog/key/overcharge
