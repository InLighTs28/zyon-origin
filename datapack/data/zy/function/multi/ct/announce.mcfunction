#> zy:multi/ct/announce
#
# Annonce le contrat du jour dans le chat.
# Notification n° 140 : « NOUVEAU CONTRAT RÉSEAU ▸ DÉTAILS DANS LE CHAT »
#
# Appelée par : zy:multi/ct/reset
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).

scoreboard players set @s zy.note 140
scoreboard players set @s zy.msg 60
execute at @s run playsound zy:ui.open player @s ~ ~ ~ 0.6 1.2
execute if score #ctype zy.ct matches 1 run tellraw @s ["", {"translate": "zy.mp.ct.t1", "fallback": "◆ Today's network contract: keep %s bearers linked for %s min (in total).", "color": "#5ae6ff", "with": [{"score": {"name": "#cn", "objective": "zy.ct"}}, {"score": {"name": "#cmin", "objective": "zy.ct"}}]}]
execute if score #ctype zy.ct matches 2 run tellraw @s ["", {"translate": "zy.mp.ct.t2", "fallback": "◆ Today's network contract: siphon %s Flux.", "color": "#5ae6ff", "with": [{"score": {"name": "#cflux", "objective": "zy.ct"}}]}]
execute if score #ctype zy.ct matches 3 run tellraw @s ["", {"translate": "zy.mp.ct.t3", "fallback": "◆ Today's network contract: master %s network events.", "color": "#5ae6ff", "with": [{"score": {"name": "#cn", "objective": "zy.ct"}}]}]
function zy:multi/ct/rew
tellraw @s ["", {"translate": "zy.mp.ct.reward", "fallback": "   Reward: %s Resonance, +50 % if your pact partner is with you (48 blocks).", "color": "gray", "with": [{"score": {"name": "#rw", "objective": "zy.tmp"}}]}]
