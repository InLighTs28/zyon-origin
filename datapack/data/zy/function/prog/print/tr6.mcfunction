#> zy:prog/print/tr6
#
# Une trace de plus pour l'Empreinte n° 6 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins
# de 60 s (zy.pc6) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak6 ;
# trop près de la dernière trace : same6 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes
# confondues (zy.pcg) : soon6. 3 traces donnent l'Empreinte (prog/print/g6).
# Notification n° 184 : « TRACE ENREGISTRÉE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect
# Scores : zy.pr6, zy.hlt, zy.pc6, zy.prn, zy.tier, zy.pt6, zy.qd6, zy.pcg, zy.qx6, zy.qz6, zy.qw6, zy.pgw et
# 2 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de la Transfusion : une trace de plus (3 donnent l'Empreinte)
execute if score @s zy.pr6 matches 1 run return 0
scoreboard players set @s zy.hlt 0
execute if score @s zy.pc6 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak6
function zy:prog/where
execute if score @s zy.pt6 matches 1.. if score #wd zy.tmp = @s zy.qd6 run function zy:prog/print/near6
execute if score #near zy.tmp matches 1 run return run function zy:prog/print/same6
execute if score @s zy.pcg matches 1.. run return run function zy:prog/print/soon6
scoreboard players operation @s zy.qx6 = #wx zy.tmp
scoreboard players operation @s zy.qz6 = #wz zy.tmp
scoreboard players operation @s zy.qd6 = #wd zy.tmp
scoreboard players set @s zy.qw6 0
scoreboard players set @s zy.pgw 0
scoreboard players add @s zy.pt6 1
scoreboard players set @s zy.pcg 3600
execute if score @s zy.pt6 matches 3.. run return run function zy:prog/print/g6
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#ffc838"}, {"translate": "zy.pr.trace", "fallback": "Trace of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.transfusion", "fallback": "Transfusion", "color": "#ffc838"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt6"}, "color": "white"}, {"text": " / 3", "color": "white"}]
