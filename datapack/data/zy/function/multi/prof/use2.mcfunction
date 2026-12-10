#> zy:multi/prof/use2
#
# Active le profil 2 et l'applique à tout le réseau.
# Notification n° 161 : « PROFIL ▸ CONTRÔLE »
#
# Appelée par : pouvoir menu, zy:cfg/run, zy:multi/prof/cycle
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.prof 2
function zy:multi/prof/apply_all
scoreboard players set @s zy.note 161
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:ui.switch player @s ~ ~ ~ 0.6 1.3
