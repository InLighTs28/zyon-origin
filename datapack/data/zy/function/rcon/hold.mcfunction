#> zy:rcon/hold
#
# 3e touche maintenue : après 6 ticks, ouvre la vue des liens (carte sous le réticule).
#
# Appelée par : zy:core/tick
# Scores :
#   zy.chold   ticks de maintien du toucher chargé.

scoreboard players add @s zy.chold 1
execute if score @s zy.chold matches 6 run function zy:rcon/open
execute if score @s zy.chold matches 600.. run function zy:rcon/release
