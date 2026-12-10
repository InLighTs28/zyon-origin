#> zy:debug/tier/0
#
# Place le ZyoN au palier 0 (Résonance au seuil exact).
#
# Appelée par : zy:debug/help
# Scores :
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.tierold palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

function zy:debug/guard
scoreboard players set @s zy.res 0
scoreboard players set @s zy.tierold 0
function zy:core/stats
function zy:hud/update
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.tier0", "fallback": "Resonance set to tier 0.", "color": "aqua"}]
