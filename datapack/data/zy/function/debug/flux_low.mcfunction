#> zy:debug/flux_low
#
# Vide le Flux (faim).
#
# Appelée par : zy:debug/help
# Scores :
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

effect give @s minecraft:hunger 3 255 true
effect clear @s minecraft:saturation
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.low", "fallback": "Flux draining…", "color": "aqua"}]
