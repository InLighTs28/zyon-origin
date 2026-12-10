#> zy:prog/wear_down
#
# Résonance venue d'autre chose que le Siphon : l'usure baisse de 1 % par 25.
#
# Appelée par : zy:prog/second
# Scores :
#   zy.sdim    usure du Siphon, en pour cent : réduit la Résonance qu'il donne.

# Résonance venue d'autre chose que le Siphon : usure −1 % par tranche de 25
scoreboard players set #c25 zy.tmp 25
scoreboard players operation #og zy.tmp /= #c25 zy.tmp
scoreboard players operation @s zy.sdim -= #og zy.tmp
execute if score @s zy.sdim matches ..0 run function zy:prog/wear_clear
