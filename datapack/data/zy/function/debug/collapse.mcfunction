#> zy:debug/collapse
#
# Force l'endormissement de tous les sceaux (test du réveil).
#
# Appelée par : zy:debug/help
# Scores :
#   zy.dorm    sur un sceau : ticks restants avant le sommeil quand il est trop loin de son ZyoN.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

function zy:debug/guard
function zy:core/begin
execute as @e[tag=zy.owned,tag=!zy.dormant] at @s run function zy:network/sleep
scoreboard players set @e[tag=zy.owned,tag=zy.dormant] zy.dorm 27
function zy:core/end
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.collapse", "fallback": "Network forced dormant: collapse in 3 s unless you get back in range.", "color": "aqua"}]
