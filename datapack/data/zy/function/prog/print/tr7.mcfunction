#> zy:prog/print/tr7
#
# Une trace de plus pour l'Empreinte n° 7 : l'exploit vient d'être réussi. Rien si l'essai précédent a moins
# de 60 s (zy.pc7) ; palier trop bas pour ta prochaine Empreinte (palier = nombre d'Empreintes + 1) : weak7 ;
# trop près de la dernière trace : same7 ; moins d'1 h de jeu depuis la dernière trace, toutes Empreintes
# confondues (zy.pcg) : soon7. 3 traces donnent l'Empreinte (prog/print/g7).
# Notification n° 184 : « TRACE ENREGISTRÉE ▸ L'EMPREINTE SE DESSINE »
#
# Appelée par : zy:prog/pearl_check
# Scores : zy.pr7, zy.pc7, zy.prn, zy.tier, zy.pt7, zy.qd7, zy.pcg, zy.qx7, zy.qz7, zy.qw7, zy.pgw, zy.note et
# 1 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vient de réussir l'exploit de l'Empreinte de l'Ancre : une trace de plus (3 donnent l'Empreinte)
execute if score @s zy.pr7 matches 1 run return 0
execute if score @s zy.pc7 matches 1.. run return 0
scoreboard players operation #pg zy.tmp = @s zy.prn
scoreboard players add #pg zy.tmp 1
execute if score @s zy.tier < #pg zy.tmp run return run function zy:prog/print/weak7
function zy:prog/where
execute if score @s zy.pt7 matches 1.. if score #wd zy.tmp = @s zy.qd7 run function zy:prog/print/near7
execute if score #near zy.tmp matches 1 run return run function zy:prog/print/same7
execute if score @s zy.pcg matches 1.. run return run function zy:prog/print/soon7
scoreboard players operation @s zy.qx7 = #wx zy.tmp
scoreboard players operation @s zy.qz7 = #wz zy.tmp
scoreboard players operation @s zy.qd7 = #wd zy.tmp
scoreboard players set @s zy.qw7 0
scoreboard players set @s zy.pgw 0
scoreboard players add @s zy.pt7 1
scoreboard players set @s zy.pcg 3600
execute if score @s zy.pt7 matches 3.. run return run function zy:prog/print/g7
scoreboard players set @s zy.note 184
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 0.9
tellraw @s ["", {"text": "◇ ", "color": "#e850e8"}, {"translate": "zy.pr.trace", "fallback": "Trace of the Print", "color": "gray"}, {"text": " "}, {"translate": "zy.pr.anchor", "fallback": "Anchor", "color": "#e850e8"}, {"text": "  "}, {"score": {"name": "@s", "objective": "zy.pt7"}, "color": "white"}, {"text": " / 3", "color": "white"}]
