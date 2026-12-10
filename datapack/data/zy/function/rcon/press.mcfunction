#> zy:rcon/press
#
# 3e touche enfoncée : commence à compter.
#
# Exécutée en tant que le ZyoN, par un pouvoir de touche.
#
# Appelée par : pouvoir swap
# Scores :
#   zy.chold   ticks de maintien du toucher chargé.

tag @s add zy.conp
scoreboard players set @s zy.chold 1
