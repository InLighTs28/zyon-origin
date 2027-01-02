#> zy:core/beat
#
# Battement de cœur : le pouvoir zy:engine l'appelle tant que le joueur a l'origine ZyoN. Remet zy.alive à 40
# ticks ; si le battement s'arrête (origine perdue), zy:core/heartbeat finit par nettoyer.
#
# Exécutée en tant que le joueur ZyoN, par le pouvoir Apoli zy:engine.
#
# Appelée par : pouvoir engine
# Scores :
#   zy.alive   battement de cœur : remis à 40 par le pouvoir zy:engine, décompté chaque tick. À 0, l'origine est perdue.

tag @s add zy.z
scoreboard players set @s zy.alive 100
