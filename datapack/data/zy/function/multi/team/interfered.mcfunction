#> zy:multi/team/interfered
#
# Message chez le propriétaire : un autre ZyoN a visé ton porteur.
# Notification n° 122 : « INTERFÉRENCE ▸ UN ZYON A VISÉ TON PORTEUR »
#
# Appelée par : zy:multi/team/interfere
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 122
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:alert.glitch player @s ~ ~ ~ 0.5 1.2
