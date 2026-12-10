#> zy:multi/hack/victim
#
# Message et perte de Sync chez la victime du piratage.
# Notification n° 135 : « UN SCEAU T'A ÉTÉ PIRATÉ »
#
# Appelée par : zy:multi/hack/done
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.

scoreboard players set @s zy.note 135
scoreboard players set @s zy.msg 60
scoreboard players remove @s zy.sync 10
playsound zy:net.backlash player @s ~ ~ ~ 0.7 1
