#> zy:multi/ct/second
#
# Chaque seconde : vérifie si le contrat du jour est rempli.
#
# Appelée par : zy:multi/second
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctday   jour du contrat suivi par ce joueur ; s'il diffère de #cday, on repart à zéro.
#   zy.ctd     contrat du jour : 1 quand il est rempli.
#   zy.ctp     contrat du jour : progression du joueur.

# en tant que ZyoN, chaque seconde (contexte de core/tick)
execute unless score #cday zy.ct matches -2147483648.. run return 0
execute unless score @s zy.ctday = #cday zy.ct run function zy:multi/ct/reset
execute if score @s zy.ctd matches 1 run return 0
execute store result score #nb zy.tmp if entity @e[tag=zy.mine,tag=!zy.cur]
execute if score #ctype zy.ct matches 1 if score #nb zy.tmp >= #cn zy.ct run scoreboard players add @s zy.ctp 1
execute if score @s zy.ctp >= #cgoal zy.ct run function zy:multi/ct/done
