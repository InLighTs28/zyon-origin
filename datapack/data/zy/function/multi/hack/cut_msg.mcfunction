#> zy:multi/hack/cut_msg
#
# Message : pas de place, lien coupé.
# Notification n° 134 : « SCEAU PIRATÉ ▸ PAS DE PLACE, LIEN COUPÉ »
#
# Appelée par : zy:multi/hack/done
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 134
scoreboard players set @s zy.msg 40
