#> zy:core/heartbeat
#
# Décompte de zy.alive à chaque tick ; à zéro, le joueur n'est plus ZyoN : son réseau est retiré.
#
# Appelée par : zy:tick
# Scores :
#   zy.alive   battement de cœur : remis à 40 par le pouvoir zy:engine, décompté chaque tick. À 0, l'origine est perdue.

scoreboard players remove @s zy.alive 1
execute if score @s zy.alive matches ..0 run function zy:core/remove
