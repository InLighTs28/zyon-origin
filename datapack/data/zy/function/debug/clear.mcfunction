#> zy:debug/clear
#
# Dissout tout le réseau et supprime les mannequins de test.
#
# Appelée par : zy:debug/help
# Scores :
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

function zy:seal/dissolve_all
kill @e[tag=zy.dbg]
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.clear", "fallback": "Network dissolved, test mobs removed.", "color": "aqua"}]
