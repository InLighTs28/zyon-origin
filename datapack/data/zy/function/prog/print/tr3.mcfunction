#> zy:prog/print/tr3
#
# Une trace de plus pour l'Empreinte n° 3 : l'exploit vient d'être réussi. Rien si la recharge zy.pc3 court
# encore ; si ton palier est trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1), la trace
# s'efface (prog/print/weak3). 3 traces, à un jour Minecraft d'écart, donnent l'Empreinte (prog/print/g3).
# Notification n° 184 : « TRACE ENREGISTRÉE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect
# Scores : zy.pr3, zy.mvt, zy.pc3, zy.prn, zy.tier, zy.pt3, zy.qd3, zy.qx3, zy.qz3, zy.qw3, zy.note, zy.msg
# (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de l'Élan : une trace de plus (3 donnent l'Empreinte)
execute if score @s zy.pr3 matches 1 run return 0
scoreboard players set @s zy.mvt 0
execute if score @s zy.pc3 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak3
function zy:prog/where
execute if score @s zy.pt3 matches 1.. if score #wd zy.tmp = @s zy.qd3 run function zy:prog/print/near3
execute if score #near zy.tmp matches 1 run return run function zy:prog/print/same3
scoreboard players operation @s zy.qx3 = #wx zy.tmp
scoreboard players operation @s zy.qz3 = #wz zy.tmp
scoreboard players operation @s zy.qd3 = #wd zy.tmp
scoreboard players set @s zy.qw3 0
scoreboard players add @s zy.pt3 1
scoreboard players set @s zy.pc3 1200
execute if score @s zy.pt3 matches 3.. run return run function zy:prog/print/g3
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#409cff"}, {"translate": "zy.pr.trace", "fallback": "Trace of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.momentum", "fallback": "Momentum", "color": "#409cff"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt3"}, "color": "white"}, {"text": " / 3", "color": "white"}]
