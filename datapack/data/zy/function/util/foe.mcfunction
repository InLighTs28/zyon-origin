#> zy:util/foe
#
# Marque un être dangereux (tag zy.foe) : hostiles connus, puis tout être moddé qui sait attaquer et n'est pas
# apprivoisé. Les animaux vanilla qui se défendent sont dans #zy:calm.
#
# Exécutée en tant que l'être à juger
#
# Appelée par : zy:seal/chan, zy:type/alteration/burst, zy:type/anchor/release, zy:type/perception/release, zy:type/relay/release, zy:util/foe_once

tag @s remove zy.foe
execute if entity @s[type=player] run return 0
execute if data entity @s Owner run return 0
execute if entity @s[type=#zy:calm] run return 0
execute if entity @s[type=#zy:hostile] run return run tag @s add zy.foe
execute if entity @s[type=minecraft:ender_dragon] run return run tag @s add zy.foe
execute store success score #atk zy.tmp run attribute @s minecraft:generic.attack_damage base get
execute if score #atk zy.tmp matches 1 run tag @s add zy.foe
