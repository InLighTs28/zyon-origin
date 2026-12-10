#> zy:cfg/hud_auto
#
# Rend le HUD de supervision visible.
#
# Appelée par : zy:cfg/hud_cycle
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

tag @s remove zy.hudoff
tellraw @s ["", {"translate": "zy.cfg.hud_auto", "fallback": "Supervision HUD: visible", "color": "aqua"}]
