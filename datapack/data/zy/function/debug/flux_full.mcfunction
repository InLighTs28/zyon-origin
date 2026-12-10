#> zy:debug/flux_full
#
# Remplit le Flux (saturation).
#
# Appelée par : zy:debug/help, zy:debug/max
# Scores :
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

effect give @s minecraft:saturation 1 30 true
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.full", "fallback": "Flux restored.", "color": "aqua"}]
