#> zy:multi/boss/rise_msg
#
# Message : la Dérive a pris forme.
# Notification n° 150 : « LA DÉRIVE S'EST INCARNÉE ▸ ABATTEZ-LA ENSEMBLE »
#
# Appelée par : zy:multi/boss/spawn
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 150
scoreboard players set @s zy.msg 80
playsound zy:alert.drift player @s ~ ~ ~ 1 0.6
tellraw @s ["", {"translate": "zy.mp.boss.rise", "fallback": "◆ The Drift has taken shape and is feeding on the ZyoN networks. Beat it together (it shrugs off blows unless two fighters hit it within 10 s).", "color": "#a569f0"}]
