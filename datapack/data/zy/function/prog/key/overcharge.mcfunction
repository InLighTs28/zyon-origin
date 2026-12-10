#> zy:prog/key/overcharge
#
# Clef Surcharge : 3 Flux de surplus rechargent l'Impulsion 10 s plus vite, ou mettent une deuxième charge en
# réserve.
#
# Appelée par : zy:type/siphon/overflow
# Scores :
#   zy.pulsecd Impulsion : ticks restants avant de pouvoir la relancer.
#   zy.pch     clef Surcharge : 1 quand une charge est en réserve.

# 3 Flux de surplus : l'Impulsion se recharge 10 s plus vite ; si elle est déjà prête, elle garde une deuxième charge
execute unless score @s zy.pulsecd matches 1.. run scoreboard players set @s zy.pch 1
scoreboard players remove @s[scores={zy.pulsecd=1..}] zy.pulsecd 200
execute if score @s zy.pulsecd matches ..-1 run scoreboard players set @s zy.pulsecd 0
particle minecraft:electric_spark ~ ~1 ~ 0.4 0.6 0.4 0.1 12 normal
