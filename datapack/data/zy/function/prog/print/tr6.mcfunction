#> zy:prog/print/tr6
#
# L'étape en cours de l'Empreinte n° 6 vient d'être réussie : on passe à la suivante (zy.pt6). Rien si l'essai
# précédent a moins de quelques secondes (zy.pc6) ; si ton palier est trop bas pour ta prochaine Empreinte
# (palier = nombre d'Empreintes + 1), l'étape ne compte pas (weak6). 3 étapes donnent l'Empreinte
# (prog/print/g6).
# Notification n° 184 : « ÉTAPE FRANCHIE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect
# Scores : zy.pr6, zy.hlt, zy.pc6, zy.prn, zy.tier, zy.pt6, zy.note, zy.msg (définitions dans
# docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de la Transfusion : étape suivante (3 donnent l'Empreinte)
execute if score @s zy.pr6 matches 1 run return 0
scoreboard players set @s zy.hlt 0
execute if score @s zy.pc6 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak6
scoreboard players add @s zy.pt6 1
scoreboard players set @s zy.pc6 5
execute if score @s zy.pt6 matches 3.. run return run function zy:prog/print/g6
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#ffc838"}, {"translate": "zy.pr.trace", "fallback": "Stage of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.transfusion", "fallback": "Transfusion", "color": "#ffc838"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt6"}, "color": "white"}, {"text": " / 3", "color": "white"}]
