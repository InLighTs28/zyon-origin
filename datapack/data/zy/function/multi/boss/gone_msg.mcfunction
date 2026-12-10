#> zy:multi/boss/gone_msg
#
# Message : la Dérive s'est dissipée.
# Notification n° 153 : « LA DÉRIVE S'EST DISSIPÉE ▸ PLACES RENDUES »
#
# Appelée par : zy:multi/boss/escape
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 153
scoreboard players set @s zy.msg 60
tellraw @s ["", {"translate": "zy.mp.boss.gone", "fallback": "◆ The Drift faded away: the stolen seals come back empty.", "color": "gray"}]
