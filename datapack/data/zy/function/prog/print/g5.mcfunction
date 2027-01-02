#> zy:prog/print/g5
#
# Accorde l'Empreinte n° 5 (2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre) : score
# zy.pr5, progrès, notification. Ne fait rien si elle est déjà acquise (« return 0 » en tête).
# Notification n° 175 : « EMPREINTE ACQUISE ▸ SCEAU PERCEPTION »
#
# Appelée par : zy:admin/print_all, zy:prog/print/give, zy:prog/print/tr5
# Scores :
#   zy.pr5     Empreinte n° 5 (Perception) : 1 si obtenue. Elle débloque ce sceau.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# en tant que ZyoN : l'Empreinte de la Perception (zy_prints.py)
execute if score @s zy.pr5 matches 1 run return 0
scoreboard players set @s zy.pr5 1
advancement grant @s only zy:zyon/print_perception
function zy:prog/count
function zy:hud/state
scoreboard players set @s zy.note 175
scoreboard players set @s zy.msg 60
playsound zy:net.up player @s ~ ~ ~ 1 1.2
playsound zy:ui.blip player @s ~ ~ ~ 0.7 1.6
particle minecraft:end_rod ~ ~1 ~ 0.5 0.8 0.5 0.05 30
tellraw @s ["", {"text": "◆ ", "color": "#dce4ff"}, {"translate": "zy.pr.got", "fallback": "Print acquired:", "color": "white"}, {"text": " "}, {"translate": "zy.pr.perception", "fallback": "Perception", "color": "#dce4ff", "bold": true}]
tellraw @s {"translate": "zy.badge.seal.erase", "fallback": "Perception"}
