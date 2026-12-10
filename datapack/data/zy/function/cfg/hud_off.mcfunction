#> zy:cfg/hud_off
#
# Cache le HUD de supervision.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

tag @s remove zy.hudon
tag @s add zy.hudoff
tellraw @s ["", {"translate": "zy.cfg.hud_off", "fallback": "Supervision HUD: hidden", "color": "gray"}]
