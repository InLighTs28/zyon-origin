#> zy:prog/print/tr5
#
# Une trace de plus pour l'Empreinte n° 5 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins
# de 60 s (zy.pc5) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak5 ;
# trop près de la dernière trace : same5 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes
# confondues (zy.pcg) : soon5. 3 traces donnent l'Empreinte (prog/print/g5).
# Notification n° 184 : « TRACE ENREGISTRÉE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/detect, zy:prog/kill_unseen
# Scores : zy.pr5, zy.dkt, zy.pc5, zy.prn, zy.tier, zy.pt5, zy.qd5, zy.pcg, zy.qx5, zy.qz5, zy.qw5, zy.pgw et
# 2 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de la Perception : une trace de plus (3 donnent l'Empreinte)
execute if score @s zy.pr5 matches 1 run return 0
scoreboard players set @s zy.dkt 0
execute if score @s zy.pc5 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak5
function zy:prog/where
execute if score @s zy.pt5 matches 1.. if score #wd zy.tmp = @s zy.qd5 run function zy:prog/print/near5
execute if score #near zy.tmp matches 1 run return run function zy:prog/print/same5
execute if score @s zy.pcg matches 1.. run return run function zy:prog/print/soon5
scoreboard players operation @s zy.qx5 = #wx zy.tmp
scoreboard players operation @s zy.qz5 = #wz zy.tmp
scoreboard players operation @s zy.qd5 = #wd zy.tmp
scoreboard players set @s zy.qw5 0
scoreboard players set @s zy.pgw 0
scoreboard players add @s zy.pt5 1
scoreboard players set @s zy.pcg 3600
execute if score @s zy.pt5 matches 3.. run return run function zy:prog/print/g5
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#dce4ff"}, {"translate": "zy.pr.trace", "fallback": "Trace of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.perception", "fallback": "Perception", "color": "#dce4ff"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt5"}, "color": "white"}, {"text": " / 3", "color": "white"}]
