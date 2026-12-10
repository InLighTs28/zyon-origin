#> zy:link/digits
#
# Découpe #v1 / #v2 en chiffres (centaines, dizaines, unités) : le HUD dessine des chiffres, pas des nombres.
#
# Appelée par : zy:link/aim, zy:link/net
# Scores :
#   zy.la2     chiffre des centaines de la valeur A affichée.
#   zy.la1     chiffre des dizaines de la valeur A affichée.
#   zy.la0     chiffre des unités de la valeur A affichée (le HUD dessine chaque chiffre).
#   zy.lb2     chiffre des centaines de la valeur B affichée.
#   zy.lb1     chiffre des dizaines de la valeur B affichée.
#   zy.lb0     chiffre des unités de la valeur B affichée.

execute if score #v1 zy.tmp matches 1000.. run scoreboard players set #v1 zy.tmp 999
execute if score #v1 zy.tmp matches ..-1 run scoreboard players set #v1 zy.tmp 0
scoreboard players operation @s zy.la2 = #v1 zy.tmp
scoreboard players operation @s zy.la2 /= #100 zy.tmp
scoreboard players operation @s zy.la1 = #v1 zy.tmp
scoreboard players operation @s zy.la1 /= #10 zy.tmp
scoreboard players operation @s zy.la1 %= #10 zy.tmp
scoreboard players operation @s zy.la0 = #v1 zy.tmp
scoreboard players operation @s zy.la0 %= #10 zy.tmp
execute if score #v2 zy.tmp matches 1000.. run scoreboard players set #v2 zy.tmp 999
execute if score #v2 zy.tmp matches ..-1 run scoreboard players set #v2 zy.tmp 0
scoreboard players operation @s zy.lb2 = #v2 zy.tmp
scoreboard players operation @s zy.lb2 /= #100 zy.tmp
scoreboard players operation @s zy.lb1 = #v2 zy.tmp
scoreboard players operation @s zy.lb1 /= #10 zy.tmp
scoreboard players operation @s zy.lb1 %= #10 zy.tmp
scoreboard players operation @s zy.lb0 = #v2 zy.tmp
scoreboard players operation @s zy.lb0 %= #10 zy.tmp
