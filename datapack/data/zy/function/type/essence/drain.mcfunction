#> zy:type/essence/drain
#
# Tu reçois : chaque porteur cède une part de sa statistique, du plus proche au plus loin, jusqu'à ton plafond
# (+6 armure, +2 attaque, +6 PV au palier 6).
#
# Appelée par : zy:type/essence/second
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.

# tu reçois : chaque porteur donne une part de sa statistique, les plus proches d'abord, jusqu'à ton plafond (+6 armure, +2 attaque, +6 PV dès le palier 6)
scoreboard players set #ba zy.tmp 600
scoreboard players set #bt zy.tmp 200
scoreboard players set #bh zy.tmp 600
execute if score @s zy.tier matches ..5 run scoreboard players set #bh zy.tmp 0
execute unless score @s zy.pr6 matches 1 run scoreboard players set #bh zy.tmp 0
execute as @e[tag=zy.mine,tag=zy.s6,tag=!zy.cur,sort=nearest] run function zy:type/essence/take
