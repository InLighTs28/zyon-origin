#> zy:core/second
#
# Travail fait une fois par seconde pour un ZyoN : liens, câbles, effets de chaque sceau, coût, pression,
# progression. Appelée par core/tick quand le compteur zy.sec atteint 20.
#
# Appelée par : zy:core/tick
# Scores :
#   zy.sec     compteur de ticks propre au ZyoN, pour découper son travail en demi-secondes et secondes.
#   zy.o5      Perception : débit de sortie (0 à 4).
#   zy.ovf     Flux de trop accumulé à barre pleine. À 30, le Siphon déborde (type/siphon/overflow).
#   zy.acc     accumulateur de fractions de Flux, pour les gains de moins d'un point par seconde.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.p16     verrou de surcharge : 1 interdit de dépasser le plafond.

scoreboard players set @s zy.sec 0
execute unless entity @s[tag=zy.adv] run function zy:adv/init
function zy:rcon/defaults
function zy:core/half
function zy:util/food
function zy:network/links
execute as @e[tag=zy.mine] run function zy:mr/calc
function zy:network/cables
execute as @e[tag=zy.mine,tag=zy.s0] at @s run function zy:type/siphon/second
execute as @e[tag=zy.mine,tag=zy.s2] at @s run particle minecraft:dust{color:[1.0,0.59,0.16],scale:0.6} ~ ~0.1 ~ 0.3 0 0.3 0 2 normal
execute if entity @e[tag=zy.mine,tag=zy.s4,limit=1] run function zy:type/alteration/second
execute as @e[tag=zy.mine,tag=zy.s5,scores={zy.o5=1..}] run function zy:type/perception/erase
execute as @e[tag=zy.mine,tag=zy.ghosted] unless entity @s[tag=zy.s5,scores={zy.o5=1..}] run function zy:type/perception/clean
execute as @e[tag=zy.mine,tag=zy.s8,tag=!zy.resist,scores={zy.o5=1..}] run function zy:type/perception/reveal
function zy:type/momentum/second
execute if score @s zy.ovf matches 30.. run function zy:type/siphon/overflow
function zy:type/essence/second
execute as @e[tag=zy.mine,scores={zy.acc=1..}] run function zy:type/life/decay
execute if score @s zy.tier matches 3.. if score @s zy.p16 matches 0 as @e[tag=zy.mine,tag=!zy.cur] at @s run function zy:network/overload_check
function zy:core/count
function zy:core/upkeep
function zy:core/pressure
function zy:aug/points
function zy:multi/second
function zy:prog/second
