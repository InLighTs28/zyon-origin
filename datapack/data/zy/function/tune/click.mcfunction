#> zy:tune/click
#
# Clic droit avec l'Émetteur en main principale : jauge suivante (ENTRÉE → SORTIE → OPTION), puis sceau
# suivant du même porteur. Rien de visé : profil suivant.
#
# Appelée par : zy:emitter/tick
# Scores :
#   zy.lcard   carte affichée par le régleur (1 sceau, 2 options du réseau…).
#   zy.tsel    ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).
#   zy.lsn     nombre de sceaux du porteur visé.

# clic droit avec l'Émetteur en main principale (après link/aim ce tick) : jauge suivante ; après la dernière jauge d'un sceau,
# le sceau suivant du même porteur (ENTRÉE > SORTIE > OPTION > sceau suivant...)
execute if score @s zy.lcard matches 2 run return run function zy:multi/prof/cycle
execute unless score @s zy.lcard matches 1.. run return 0
function zy:tune/bits
scoreboard players set #last zy.tmp 1
execute if score #b2 zy.tmp matches 1 run scoreboard players set #last zy.tmp 2
execute if score #b4 zy.tmp matches 1 run scoreboard players set #last zy.tmp 3
execute if score @s zy.tsel >= #last zy.tmp if score @s zy.lsn matches 2.. run return run function zy:tune/next_seal
scoreboard players add @s zy.tsel 1
execute if score @s zy.tsel > #last zy.tmp run scoreboard players set @s zy.tsel 1
function zy:tune/fixsel
playsound zy:ui.tick player @s ~ ~ ~ 0.6 1.25
function zy:tune/push
