#> zy:debug/guard
#
# Refuse la commande si le joueur n'est pas ZyoN (les autres fonctions debug commencent par elle).
#
# Appelée par : zy:debug/collapse, zy:debug/event, zy:debug/info, zy:debug/max, zy:debug/oath_ready, zy:debug/overload, et 11 autres
# Scores :
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

execute unless entity @s[tag=zy.z] run tellraw @s ["", {"translate": "zy.dbg.notzyon", "fallback": "▸ You are not a Zyon: pick the origin first.", "color": "red"}]
