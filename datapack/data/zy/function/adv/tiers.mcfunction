#> zy:adv/tiers
#
# Accorde les progrès de palier déjà atteints (utile après une mise à jour ou un retour en arrière).
#
# Appelée par : zy:adv/init, zy:core/tier_up
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.

execute if score @s zy.tier matches 1.. run advancement grant @s only zy:zyon/tier_1
execute if score @s zy.tier matches 2.. run advancement grant @s only zy:zyon/tier_2
execute if score @s zy.tier matches 3.. run advancement grant @s only zy:zyon/tier_3
execute if score @s zy.tier matches 4.. run advancement grant @s only zy:zyon/tier_4
execute if score @s zy.tier matches 5.. run advancement grant @s only zy:zyon/tier_5
execute if score @s zy.tier matches 6.. run advancement grant @s only zy:zyon/tier_6
execute if score @s zy.tier matches 7.. run advancement grant @s only zy:zyon/tier_7
