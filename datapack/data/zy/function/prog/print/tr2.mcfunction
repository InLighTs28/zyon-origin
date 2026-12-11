#> zy:prog/print/tr2
#
# Une trace de plus pour l'Empreinte n° 2 : l'exploit vient d'être réussi. Rien si la recharge zy.pc2 court
# encore ; si ton palier est trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1), la trace
# s'efface (prog/print/weak2). 3 traces, à un jour Minecraft d'écart, donnent l'Empreinte (prog/print/g2).
# Notification n° 184 : « TRACE ENREGISTRÉE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect
# Scores : zy.pr2, zy.rlt, zy.pc2, zy.prn, zy.tier, zy.pt2, zy.qd2, zy.qx2, zy.qz2, zy.qw2, zy.note, zy.msg
# (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte du Relais : une trace de plus (3 donnent l'Empreinte)
execute if score @s zy.pr2 matches 1 run return 0
scoreboard players set @s zy.rlt 0
execute if score @s zy.pc2 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak2
function zy:prog/where
execute if score @s zy.pt2 matches 1.. if score #wd zy.tmp = @s zy.qd2 run function zy:prog/print/near2
execute if score #near zy.tmp matches 1 run return run function zy:prog/print/same2
scoreboard players operation @s zy.qx2 = #wx zy.tmp
scoreboard players operation @s zy.qz2 = #wz zy.tmp
scoreboard players operation @s zy.qd2 = #wd zy.tmp
scoreboard players set @s zy.qw2 0
scoreboard players add @s zy.pt2 1
scoreboard players set @s zy.pc2 1200
execute if score @s zy.pt2 matches 3.. run return run function zy:prog/print/g2
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#ff9628"}, {"translate": "zy.pr.trace", "fallback": "Trace of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.relay", "fallback": "Relay", "color": "#ff9628"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt2"}, "color": "white"}, {"text": " / 3", "color": "white"}]
