#> zy:msg/select/siphon
#
# Sélectionne le sceau « siphon » dans la roue (zy.sel), l'annonce et met le HUD à jour.
# Notification n° 26 : « SCEAU ▸ SIPHON »
#
# Appelée par : zy:core/announce, zy:core/cycle_next_step, zy:core/cycle_prev_step, zy:core/swap_to_siphon
# Scores :
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.sel 0
scoreboard players set @s zy.note 26
scoreboard players set @s zy.msg 30
playsound zy:ui.blip player @s ~ ~ ~ 0.5 1.8
playsound zy:ui.click player @s ~ ~ ~ 0.3 2
function zy:hud/update
