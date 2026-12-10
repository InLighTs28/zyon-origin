#> zy:debug/tier/7
#
# Place le ZyoN au palier 7 (Résonance au seuil exact).
#
# Appelée par : zy:debug/help, zy:debug/max
# Scores :
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.tierold palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

function zy:debug/guard
scoreboard players set @s zy.res 120000
scoreboard players set @s zy.tierold 6
function zy:core/stats
function zy:hud/update
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.tier7", "fallback": "Resonance set to tier 7.", "color": "aqua"}]
