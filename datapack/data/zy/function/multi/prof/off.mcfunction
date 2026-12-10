#> zy:multi/prof/off
#
# Désactive les profils.
# Notification n° 163 : « PROFIL COUPÉ ▸ DOSAGES CONSERVÉS »
#
# Appelée par : pouvoir menu, zy:cfg/run
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.prof 0
scoreboard players set @s zy.note 163
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:ui.switch player @s ~ ~ ~ 0.6 0.9
