#> zy:network/links
#
# Recalcule chaque seconde qui est relié au ZyoN. Le ZyoN est la source (zy.hop = -1) ; network/spread est
# appelé 6 fois : chaque appel ajoute un « saut » (un porteur proche d'un porteur déjà relié rejoint le
# réseau). C'est une propagation en largeur sans boucle, plafonnée à 6 sauts. Les porteurs non joints
# s'endorment, ceux qui reviennent se réveillent.
#
# Exécutée en tant que le ZyoN, depuis core/second.
#
# Appelée par : zy:core/second
# Scores : zy.hop, zy.pr2, zy.tier, zy.range, zy.p12, zy.rr2, zy.sigmin (définitions dans docs/GLOSSAIRE.md)

tag @e[tag=zy.owned] remove zy.live
tag @e[tag=zy.owned] remove zy.viarel
tag @s add zy.live
scoreboard players set @s zy.hop -1
scoreboard players set #rm zy.tmp 100
execute if score @s zy.pr2 matches 1 run scoreboard players set #rm zy.tmp 150
execute if score @s zy.tier matches 5.. if score @s zy.pr2 matches 1 run scoreboard players set #rm zy.tmp 200
scoreboard players operation #r2 zy.tmp = @s zy.range
scoreboard players operation #r2 zy.tmp *= #rm zy.tmp
scoreboard players operation #r2 zy.tmp /= #100 zy.tmp
scoreboard players operation #k zy.tmp = @s zy.p12
scoreboard players add #k zy.tmp 2
scoreboard players operation #r2 zy.tmp *= #k zy.tmp
scoreboard players set #k zy.tmp 4
scoreboard players operation #r2 zy.tmp /= #k zy.tmp
execute if score #r2 zy.tmp < @s zy.range run scoreboard players operation #r2 zy.tmp = @s zy.range
execute store result storage zy:m r.r2 int 1 run scoreboard players get #r2 zy.tmp
scoreboard players operation @s zy.rr2 = #r2 zy.tmp
scoreboard players operation @s zy.rr2 = #r2 zy.tmp
scoreboard players operation @s zy.rr2 = #r2 zy.tmp
# La propagation est appelée six fois à la suite : chaque appel avance le réseau d'un saut. Six appels = six
# sauts au plus depuis le ZyoN, sans boucle infinie possible. « with storage » passe zy:m r en arguments de
# macro.
function zy:network/spread with storage zy:m r
function zy:network/spread with storage zy:m r
function zy:network/spread with storage zy:m r
function zy:network/spread with storage zy:m r
function zy:network/spread with storage zy:m r
function zy:network/spread with storage zy:m r
execute store result storage zy:m r.rx int 2 run scoreboard players get @s zy.range
function zy:multi/react/far with storage zy:m r
execute as @e[tag=zy.owned,tag=!zy.live,tag=!zy.dormant] at @s run function zy:network/sleep
execute as @e[tag=zy.owned,tag=zy.live,tag=zy.dormant] at @s run function zy:network/wake
execute as @e[tag=zy.owned,tag=zy.dormant] at @s run function zy:network/dormant_tick
function zy:network/relay_check with storage zy:m r
execute store result storage zy:m r.t1 int 0.34 run scoreboard players get @s zy.range
execute store result storage zy:m r.t2 int 0.67 run scoreboard players get @s zy.range
function zy:network/tension with storage zy:m r
scoreboard players set @s zy.sigmin 100
execute as @e[tag=zy.live,tag=!zy.cur] run function zy:network/signal
tag @e[tag=zy.live] remove zy.live
