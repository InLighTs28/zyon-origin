#> zy:prog/wear_rest
#
# Une minute sans siphonner : usure −10 %.
#
# Appelée par : zy:prog/second
# Scores :
#   zy.sid     secondes d'affilée sans siphonner.
#   zy.sdim    usure du Siphon, en pour cent : réduit la Résonance qu'il donne.

scoreboard players set @s zy.sid 0
scoreboard players remove @s zy.sdim 10
execute if score @s zy.sdim matches ..0 run function zy:prog/wear_clear
