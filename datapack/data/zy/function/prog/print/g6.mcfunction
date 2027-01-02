#> zy:prog/print/g6
#
# Accorde l'Empreinte n° 6 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score
# zy.pr6, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête).
# Notification n° 176 : « EMPREINTE ACQUISE ▸ SCEAU TRANSFUSION »
#
# Appelée par : zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr6
# Scores :
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# en tant que ZyoN : l'Empreinte de la Transfusion (zy_prints.py)
execute if score @s zy.pr6 matches 1 run return 0
scoreboard players set @s zy.pr6 1
advancement grant @s only zy:zyon/print_transfusion
function zy:prog/count
function zy:hud/state
scoreboard players set @s zy.note 176
scoreboard players set @s zy.msg 60
playsound zy:net.up player @s ~ ~ ~ 1 1.2
playsound zy:ui.blip player @s ~ ~ ~ 0.7 1.6
particle minecraft:end_rod ~ ~1 ~ 0.5 0.8 0.5 0.05 30
tellraw @s ["", {"text": "◆ ", "color": "#ffc838"}, {"translate": "zy.pr.got", "fallback": "Print acquired:", "color": "white"}, {"text": " "}, {"translate": "zy.pr.transfusion", "fallback": "Transfusion", "color": "#ffc838", "bold": true}]
tellraw @s {"translate": "zy.badge.seal.essence", "fallback": "Transfusion"}
