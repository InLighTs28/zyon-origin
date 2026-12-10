#> zy:cfg/hud_cycle
#
# Bascule le HUD de supervision entre visible et caché.
#
# Appelée par : pouvoir menu, zy:cfg/run, zy:debug/hud
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

execute if entity @s[tag=zy.hudoff] run return run function zy:cfg/hud_auto
tag @s add zy.hudoff
tellraw @s ["", {"translate": "zy.cfg.hud_off2", "fallback": "Supervision HUD: hidden", "color": "gray"}]
