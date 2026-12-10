#> zy:rcon/release
#
# 3e touche relâchée : un appui court fait l'échange rapide de sceau, un appui long ferme la vue.
#
# Appelée par : pouvoir swap, zy:rcon/hold
# Scores :
#   zy.chold   ticks de maintien du toucher chargé.
#   zy.con     1 quand la console (menu) est ouverte : la plaque de notification se cache.
#   zy.lcard   carte affichée par le régleur (1 sceau, 2 options du réseau…).

tag @s remove zy.conp
execute if score @s zy.chold matches ..5 run function zy:core/swap
execute if score @s zy.con matches 1 run playsound zy:console.close player @s ~ ~ ~ 0.6 1.1
scoreboard players set @s zy.con 0
scoreboard players set @s zy.chold 0
tag @e[tag=zy.lsel] remove zy.lsel
scoreboard players set @s zy.lcard 0
