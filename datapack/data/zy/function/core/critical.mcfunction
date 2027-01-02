#> zy:core/critical
#
# Flux critique (1 à 6 points de faim) : un dégât de contrecoup toutes les 3 s et, toutes les 5 s, le sceau le
# plus lointain s'endort. Le joueur est poussé à se nourrir par le réseau.
#
# Appelée par : zy:core/pressure
# Scores :
#   zy.crit    1 quand le Flux est critique (6 ou moins).
#   zy.vit     cœurs du joueur en PV entiers, tenus à jour par le jeu (évite de lire son NBT).

scoreboard players add @s zy.crit 1
execute if score @s zy.crit matches 1 run function zy:msg/critical
scoreboard players operation #c zy.tmp = @s zy.crit
scoreboard players set #k zy.tmp 3
scoreboard players operation #c zy.tmp %= #k zy.tmp
execute if score #c zy.tmp matches 0 unless score @s zy.vit matches ..4 run damage @s 1 zy:backlash
scoreboard players operation #c zy.tmp = @s zy.crit
scoreboard players set #k zy.tmp 5
scoreboard players operation #c zy.tmp %= #k zy.tmp
execute if score #c zy.tmp matches 0 as @e[tag=zy.mine,tag=!zy.cur,tag=!zy.dormant,sort=furthest,limit=1] at @s run function zy:network/sleep
