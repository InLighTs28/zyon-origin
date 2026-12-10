#> zy:prog/wear_clear
#
# Usure revenue à zéro : notification.
# Notification n° 182 : « SIPHON REPOSÉ ▸ RÉSONANCE PLEINE »
#
# Appelée par : zy:prog/wear_down, zy:prog/wear_rest
# Scores :
#   zy.sdim    usure du Siphon, en pour cent : réduit la Résonance qu'il donne.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.sdim 0
scoreboard players set @s zy.note 182
scoreboard players set @s zy.msg 40
