#> zy:multi/hack/hint
#
# Indice : « accroupis-toi pour pirater ».
# Notification n° 130 : « PVP ▸ ACCROUPIS-TOI POUR PIRATER CE SCEAU »
#
# Appelée par : zy:multi/hack/aim
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 130
scoreboard players set @s zy.msg 6
function zy:tune/push
