#> zy:prog/av/capped
#
# Première fois que la Résonance bute à ce palier : notification « signal plafonné » et énigme de l'étape qui
# ouvre la suite (zy.avn).
# Notification n° 187 : « SIGNAL PLAFONNÉ ▸ LE MONDE T'ATTEND »
#
# Appelée par : zy:prog/gate
# Scores :
#   zy.avn     palier où le joueur a déjà été prévenu que sa Résonance est plafonnée (0 = à revérifier).
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# première fois que la Résonance s'arrête à ce palier : une énigme sur l'étape qui ouvre le suivant
scoreboard players operation @s zy.avn = #am zy.tmp
scoreboard players set @s zy.note 187
scoreboard players set @s zy.msg 80
playsound zy:ui.blip player @s ~ ~ ~ 0.6 0.5
execute if score #am zy.tmp matches 1 run tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.av.capped", "fallback": "Your signal hits a ceiling.", "color": "gray"}, {"text": " "}, {"translate": "zy.av.deep", "fallback": "Descend below the stone, where it turns dark.", "color": "#8a7aa8", "italic": true}]
execute if score #am zy.tmp matches 2 run tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.av.capped", "fallback": "Your signal hits a ceiling.", "color": "gray"}, {"text": " "}, {"translate": "zy.av.nether", "fallback": "Your signal looks for a heat that is not of this world.", "color": "#8a7aa8", "italic": true}]
execute if score #am zy.tmp matches 3 run tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.av.capped", "fallback": "Your signal hits a ceiling.", "color": "gray"}, {"text": " "}, {"translate": "zy.av.keep", "fallback": "Black walls beyond the fire keep an echo.", "color": "#8a7aa8", "italic": true}]
execute if score #am zy.tmp matches 4 run tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.av.capped", "fallback": "Your signal hits a ceiling.", "color": "gray"}, {"text": " "}, {"translate": "zy.av.eye", "fallback": "An eye will lead you underground, to a sleeping gate.", "color": "#8a7aa8", "italic": true}]
execute if score #am zy.tmp matches 5 run tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.av.capped", "fallback": "Your signal hits a ceiling.", "color": "gray"}, {"text": " "}, {"translate": "zy.av.void", "fallback": "At the edge of the world, something rules the void.", "color": "#8a7aa8", "italic": true}]
execute if score #am zy.tmp matches 6 run tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.av.capped", "fallback": "Your signal hits a ceiling.", "color": "gray"}, {"text": " "}, {"translate": "zy.av.shade", "fallback": "A three-headed shadow, or a city that listens in the dark.", "color": "#8a7aa8", "italic": true}]
