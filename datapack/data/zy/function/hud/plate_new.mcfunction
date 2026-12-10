#> zy:hud/plate_new
#
# Nouvelle notification : remet l'animation à zéro et cherche la largeur de la plaque.
#
# Appelée par : zy:hud/plate
# Scores :
#   zy.nlast   zy.note déjà affichée.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.nage    âge en ticks de la plaque de notification.
#   zy.qplw    largeur de la plaque envoyée au HUD.

scoreboard players operation @s zy.nlast = @s zy.note
scoreboard players set @s zy.nage 0
scoreboard players set #pw zy.tmp 0
function zy:hud/plate_lookup
scoreboard players operation @s zy.qplw = #pw zy.tmp
apoli:resource operation @s zy:hud/plate_w = #pw zy.tmp
