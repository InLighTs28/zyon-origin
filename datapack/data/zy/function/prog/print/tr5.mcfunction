#> zy:prog/print/tr5
#
# L'étape en cours de l'Empreinte n° 5 vient d'être réussie : on passe à la suivante (zy.pt5). Rien si l'essai
# précédent a moins de quelques secondes (zy.pc5) ; si ton palier est trop bas pour ta prochaine Empreinte
# (palier = nombre d'Empreintes + 1), l'étape ne compte pas (weak5). 3 étapes donnent l'Empreinte
# (prog/print/g5).
# Notification n° 184 : « ÉTAPE FRANCHIE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect, zy:prog/kill_unseen
# Scores : zy.pr5, zy.dkt, zy.pc5, zy.prn, zy.tier, zy.pt5, zy.note, zy.msg (définitions dans
# docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de la Perception : étape suivante (3 donnent l'Empreinte)
execute if score @s zy.pr5 matches 1 run return 0
scoreboard players set @s zy.dkt 0
execute if score @s zy.pc5 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak5
scoreboard players add @s zy.pt5 1
scoreboard players set @s zy.pc5 5
execute if score @s zy.pt5 matches 3.. run return run function zy:prog/print/g5
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#dce4ff"}, {"translate": "zy.pr.trace", "fallback": "Stage of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.perception", "fallback": "Perception", "color": "#dce4ff"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt5"}, "color": "white"}, {"text": " / 3", "color": "white"}]
