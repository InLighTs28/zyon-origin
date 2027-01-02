#> zy:prog/print/tr3
#
# L'étape en cours de l'Empreinte n° 3 vient d'être réussie : on passe à la suivante (zy.pt3). Rien si l'essai
# précédent a moins de quelques secondes (zy.pc3) ; si ton palier est trop bas pour ta prochaine Empreinte
# (palier = nombre d'Empreintes + 1), l'étape ne compte pas (weak3). 3 étapes donnent l'Empreinte
# (prog/print/g3).
# Notification n° 184 : « ÉTAPE FRANCHIE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect
# Scores : zy.pr3, zy.mvt, zy.pc3, zy.prn, zy.tier, zy.pt3, zy.note, zy.msg (définitions dans
# docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'étape en cours de l'Empreinte de l'Élan : étape suivante (3 donnent l'Empreinte)
execute if score @s zy.pr3 matches 1 run return 0
scoreboard players set @s zy.mvt 0
execute if score @s zy.pc3 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak3
scoreboard players add @s zy.pt3 1
scoreboard players set @s zy.pc3 5
execute if score @s zy.pt3 matches 3.. run return run function zy:prog/print/g3
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#409cff"}, {"translate": "zy.pr.trace", "fallback": "Stage of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.momentum", "fallback": "Momentum", "color": "#409cff"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt3"}, "color": "white"}, {"text": " / 3", "color": "white"}]
