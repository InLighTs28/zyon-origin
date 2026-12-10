#> zy:aug/points
#
# Calcule les points d'augmentation mérités (2 par palier + 1 par exploit, Empreinte et rang d'explorateur) et
# donne la différence avec ce qui a déjà été donné.
#
# Appelée par : zy:core/second
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.prn     nombre d'Empreintes obtenues.
#   zy.spgiven points d'augmentation déjà donnés.

scoreboard players operation #exp zy.tmp = @s zy.tier
scoreboard players operation #exp zy.tmp += @s zy.tier
execute if entity @s[advancements={zy:zyon/first_seal=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/shatter=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/colossus=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/overload=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/relay=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/collapse=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/full_net=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/anchor=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/oath=true}] run scoreboard players add #exp zy.tmp 1
execute if score @s zy.prn matches 1.. run scoreboard players operation #exp zy.tmp += @s zy.prn
execute if entity @s[advancements={zy:zyon/explore_1=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/explore_2=true}] run scoreboard players add #exp zy.tmp 1
execute if entity @s[advancements={zy:zyon/explore_3=true}] run scoreboard players add #exp zy.tmp 1
execute if score #exp zy.tmp > @s zy.spgiven run function zy:aug/owe
