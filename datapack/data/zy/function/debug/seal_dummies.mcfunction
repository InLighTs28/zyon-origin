#> zy:debug/seal_dummies
#
# Scelle tous les mannequins avec le sceau sélectionné.
#
# Appelée par : zy:debug/help, zy:debug/oath_ready
# Scores :
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

function zy:debug/guard
function zy:core/begin
execute as @e[tag=zy.dbg] at @s run function zy:debug/force_apply
function zy:core/count
function zy:hud/update
function zy:core/end
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.sealed", "fallback": "Armed seal applied to every test mob.", "color": "aqua"}]
