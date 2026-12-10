#> zy:multi/hack/alarm
#
# Alarme d'intrusion chez la victime.
# Notification n° 131 : « INTRUSION ▸ UN ZYON PIRATE UN DE TES SCEAUX »
#
# Appelée par : zy:multi/hack/alert
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 131
scoreboard players set @s zy.msg 60
playsound zy:alert.intrusion player @s ~ ~ ~ 0.7 1
