#> zy:multi/prof/msg_nomate
#
# Refus (nomate) : notification et son.
# Notification n° 167 : « AUCUN PARTENAIRE DE PACTE EN LIGNE »
#
# Appelée par : zy:multi/prof/share
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 167
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6
