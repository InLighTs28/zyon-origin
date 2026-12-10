#> zy:prog/support
#
# Transfusion en soutien (sur soi) : +3 de Résonance par porteur aidé et par seconde (4 au plus).
#
# Appelée par : zy:type/essence/support
# Scores :
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.

# en tant que ZyoN qui donne ses propres statistiques (Transfusion sur soi) : +3 de Résonance par porteur aidé (4 au plus) et par seconde
scoreboard players set #sup zy.tmp 0
execute if score #pa zy.tmp matches 1.. run scoreboard players set #sup zy.tmp 1
execute if score #pt zy.tmp matches 1.. run scoreboard players set #sup zy.tmp 1
execute if score #ph zy.tmp matches 1.. run scoreboard players set #sup zy.tmp 1
execute if score #sup zy.tmp matches 0 run return 0
execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur]
execute if score #n zy.tmp matches 5.. run scoreboard players set #n zy.tmp 4
scoreboard players set #c3 zy.tmp 3
scoreboard players operation #n zy.tmp *= #c3 zy.tmp
scoreboard players operation @s zy.res += #n zy.tmp
