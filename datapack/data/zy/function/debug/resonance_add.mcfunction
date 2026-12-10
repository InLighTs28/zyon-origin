#> zy:debug/resonance_add
#
# Ajoute 1 000 de Résonance.
#
# Appelée par : zy:debug/help
# Scores :
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

scoreboard players add @s zy.res 1000
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.res", "fallback": "+1,000 Resonance.", "color": "aqua"}]
