#> zy:emitter/deny_charge
#
# Tir refusé (charge) : notification et son d'échec.
# Notification n° 90 : « CHARGE D'ABORD TA MAIN »
#
# Appelée par : zy:emitter/try
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.note 90
scoreboard players set @s zy.msg 40
playsound zy:seal.resist player @s ~ ~ ~ 0.5 1.4
tag @s remove zy.cur
