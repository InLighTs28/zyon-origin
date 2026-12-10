#> zy:emitter/none
#
# Pas d'Émetteur en main : efface l'indicateur.
#
# Appelée par : zy:emitter/tick
# Scores :
#   zy.use     clics droits avec un champignon biscornu sur bâton (l'objet de base de l'Émetteur).
#   zy.qemit   dernier état de l'Émetteur envoyé au HUD (cache).

scoreboard players set @s zy.use 0
scoreboard players set #eui zy.tmp 0
execute unless score @s zy.qemit = #eui zy.tmp run function zy:emitter/ui_push
