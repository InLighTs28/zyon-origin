#> zy:multi/prof/msg_noaim
#
# Refus (noaim) : notification et son.
# Notification n° 169 : « RIEN À ENREGISTRER ▸ RÈGLE D'ABORD UN PORTEUR »
#
# Appelée par : zy:multi/prof/save
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 169
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:seal.resist player @s ~ ~ ~ 0.4 1.6
