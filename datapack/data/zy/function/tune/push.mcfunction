#> zy:tune/push
#
# Envoie l'état du régleur à la ressource Apoli zy:hud/tune_v, seulement s'il a changé (zy.qtune).
#
# Appelée par : zy:link/aim, zy:link/net, zy:multi/hack/aim, zy:multi/hack/hint, zy:tune/click, zy:tune/down, et 2 autres
# Scores :
#   zy.lcard   carte affichée par le régleur (1 sceau, 2 options du réseau…).
#   zy.qtune   dernière valeur du régleur envoyée au HUD (cache).

# Ressource du HUD zy:hud/tune_v = mode*1e6 + jauge*1e5 + type*1e4 + ENTRÉE*10 + SORTIE (5 = canal absent) ; envoyée quand elle change
scoreboard players set #tq zy.tmp 0
execute if score @s zy.lcard matches 1.. run function zy:tune/pack
execute unless score @s zy.qtune = #tq zy.tmp run apoli:resource operation @s zy:hud/tune_v = #tq zy.tmp
scoreboard players operation @s zy.qtune = #tq zy.tmp
