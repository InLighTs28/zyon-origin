#> zy:multi/react/tp_cmp
#
# Calcule l'écart de position (valeurs absolues) avec le tick précédent et marque zy.xtp.
#
# Appelée par : zy:multi/react/tp
# Scores :
#   zy.tpx     réaction Ancre : X mémorisé.
#   zy.tpy     réaction Ancre : Y mémorisé.
#   zy.tpz     réaction Ancre : Z mémorisé.
#   zy.tpt     réaction Ancre : ticks de protection après une téléportation détectée.

scoreboard players operation #dx zy.tmp = #x zy.tmp
scoreboard players operation #dx zy.tmp -= @s zy.tpx
execute if score #dx zy.tmp matches ..-1 run scoreboard players operation #dx zy.tmp *= #m1 zy.tmp
scoreboard players operation #dy zy.tmp = #y zy.tmp
scoreboard players operation #dy zy.tmp -= @s zy.tpy
execute if score #dy zy.tmp matches ..-1 run scoreboard players operation #dy zy.tmp *= #m1 zy.tmp
scoreboard players operation #dz zy.tmp = #z zy.tmp
scoreboard players operation #dz zy.tmp -= @s zy.tpz
execute if score #dz zy.tmp matches ..-1 run scoreboard players operation #dz zy.tmp *= #m1 zy.tmp
scoreboard players operation #dx zy.tmp += #dy zy.tmp
scoreboard players operation #dx zy.tmp += #dz zy.tmp
execute if score #dx zy.tmp matches 12.. run tag @s add zy.xtp
execute if score #dx zy.tmp matches 12.. run scoreboard players set @s zy.tpt 600
