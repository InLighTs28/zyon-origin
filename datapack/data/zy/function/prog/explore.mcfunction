#> zy:prog/explore
#
# Rangs d'explorateur : 3, 10 et 20 découvertes.
#
# Appelée par : zy:prog/disc/b, zy:prog/disc/s
# Scores :
#   zy.disc    nombre de découvertes (biomes rares et structures).

execute if score @s zy.disc matches 3.. unless entity @s[advancements={zy:zyon/explore_1=true}] run function zy:prog/explore_note
execute if score @s zy.disc matches 3.. run advancement grant @s only zy:zyon/explore_1
execute if score @s zy.disc matches 10.. unless entity @s[advancements={zy:zyon/explore_2=true}] run function zy:prog/explore_note
execute if score @s zy.disc matches 10.. run advancement grant @s only zy:zyon/explore_2
execute if score @s zy.disc matches 20.. unless entity @s[advancements={zy:zyon/explore_3=true}] run function zy:prog/explore_note
execute if score @s zy.disc matches 20.. run advancement grant @s only zy:zyon/explore_3
