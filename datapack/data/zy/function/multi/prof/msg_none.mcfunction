#> zy:multi/prof/msg_none
#
# Refus (none) : notification et son.
# Notification n° 168 : « AUCUN PROFIL ACTIF ▸ CHOISIS-EN UN »
#
# Appelée par : zy:multi/prof/save, zy:multi/prof/share
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 168
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6
