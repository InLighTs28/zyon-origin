#> zy:emitter/deny_flux
#
# Tir refusé (flux) : notification et son d'échec.
# Notification n° 92 : « FLUX TROP BASSE POUR ÉMETTRE »
#
# Appelée par : zy:emitter/try, zy:multi/hack/aim
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 92
scoreboard players set @s zy.msg 40
playsound zy:seal.resist player @s ~ ~ ~ 0.5 1.4
tag @s remove zy.cur
