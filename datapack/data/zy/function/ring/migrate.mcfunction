#> zy:ring/migrate
#
# Migration : les anneaux des toutes premières versions utilisaient une armure de cheval en cuir, ils passent
# à la flèche à pointe.
#
# Appelée par : zy:global_second

# les anneaux posés par les versions d'avant la sortie utilisent encore leather_horse_armor : les passer en tipped_arrow
data modify entity @s item.components."minecraft:potion_contents".custom_color set from entity @s item.components."minecraft:dyed_color".rgb
data remove entity @s item.components."minecraft:dyed_color"
data modify entity @s item.id set value "minecraft:tipped_arrow"
