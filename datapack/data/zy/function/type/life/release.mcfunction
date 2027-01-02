#> zy:type/life/release
#
# Rupture d'un sceau de Vie : les dégâts accumulés reviennent ×3 (×6 au palier 6).
#
# Appelée par : zy:seal/release
# Scores :
#   zy.acc     accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.

function zy:fx/scan/life
particle minecraft:damage_indicator ~ ~1 ~ 0.3 0.5 0.3 0.2 10 normal
playsound minecraft:entity.warden.heartbeat player @a ~ ~ ~ 1.5 1.3
scoreboard players operation #v zy.tmp = @s zy.acc
scoreboard players set #k zy.tmp 3
execute if score @a[tag=zy.cur,limit=1] zy.tier matches 6.. run scoreboard players set #k zy.tmp 6
scoreboard players operation #v zy.tmp *= #k zy.tmp
scoreboard players operation #v zy.tmp *= #tn zy.tmp
scoreboard players operation #v zy.tmp /= #10 zy.tmp
execute if score #v zy.tmp matches ..0 run return 0
function zy:util/dec
function zy:type/life/hit with storage zy:m dec
particle dust{color:[0.94,0.25,0.28],scale:2.0} ~ ~1 ~ 0.5 0.7 0.5 0 50 normal
playsound zy:alert.critical player @a ~ ~ ~ 1.2 0.8
