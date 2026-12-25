#> zy:prog/print/tr4
#
# Une trace de plus pour l'Empreinte n° 4 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins
# de 60 s (zy.pc4) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak4 ;
# trop près de la dernière trace : same4 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes
# confondues (zy.pcg) : soon4. 3 traces donnent l'Empreinte (prog/print/g4).
# Notification n° 184 : « TRACE ENREGISTRÉE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect
# Scores : zy.pr4, zy.pc4, zy.prn, zy.tier, zy.pt4, zy.qd4, zy.pcg, zy.qx4, zy.qz4, zy.qw4, zy.pgw, zy.note et
# 1 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de l'Altération : une trace de plus (3 donnent l'Empreinte)
execute if score @s zy.pr4 matches 1 run return 0
execute if score @s zy.pc4 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak4
function zy:prog/where
execute if score @s zy.pt4 matches 1.. if score #wd zy.tmp = @s zy.qd4 run function zy:prog/print/near4
execute if score #near zy.tmp matches 1 run return run function zy:prog/print/same4
execute if score @s zy.pcg matches 1.. run return run function zy:prog/print/soon4
scoreboard players operation @s zy.qx4 = #wx zy.tmp
scoreboard players operation @s zy.qz4 = #wz zy.tmp
scoreboard players operation @s zy.qd4 = #wd zy.tmp
scoreboard players set @s zy.qw4 0
scoreboard players set @s zy.pgw 0
scoreboard players add @s zy.pt4 1
scoreboard players set @s zy.pcg 3600
execute if score @s zy.pt4 matches 3.. run return run function zy:prog/print/g4
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#60dc60"}, {"translate": "zy.pr.trace", "fallback": "Trace of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.alteration", "fallback": "Alteration", "color": "#60dc60"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt4"}, "color": "white"}, {"text": " / 3", "color": "white"}]
