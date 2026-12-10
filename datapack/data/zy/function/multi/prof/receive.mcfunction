#> zy:multi/prof/receive
#
# Reçoit le profil du partenaire.
# Notification n° 166 : « TON PARTENAIRE T'A ENVOYÉ UN PROFIL »
#
# Appelée par : zy:multi/prof/share
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

function zy:multi/prof/init
function zy:multi/prof/store
scoreboard players set @s zy.note 166
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:net.up player @s ~ ~ ~ 0.6 1.4
