#> zy:prog/wear_up
#
# Siphon utilisé seul pendant une minute : usure +10 % (60 % au plus).
# Notification n° 181 : « SIPHON USÉ ▸ SA RÉSONANCE -10 % »
#
# Appelée par : zy:prog/second
# Scores :
#   zy.sst     secondes d'affilée à siphonner.
#   zy.sdim    usure du Siphon, en pour cent : réduit la Résonance qu'il donne.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.sst 0
execute if score @s zy.sdim matches 60.. run return 0
scoreboard players add @s zy.sdim 10
scoreboard players set @s zy.note 181
scoreboard players set @s zy.msg 40
