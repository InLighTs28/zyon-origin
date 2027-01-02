#> zy:prog/av/open_note
#
# Notification « le réseau s'ouvre » quand une étape débloque la Résonance.
# Notification n° 188 : « LE RÉSEAU S'OUVRE ▸ LA RÉSONANCE REPREND »
#
# Appelée par : zy:prog/av/open
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 188
scoreboard players set @s zy.msg 60
playsound zy:net.up player @s ~ ~ ~ 0.8 1.0
tellraw @s ["", {"text": "◆ ", "color": "#a569f0"}, {"translate": "zy.av.opened", "fallback": "The network opens wider.", "color": "white"}]
