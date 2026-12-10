#> zy:debug/cooldowns
#
# Remet à zéro toutes les recharges.
#
# Appelée par : zy:debug/help, zy:debug/max, zy:debug/reset
# Scores :
#   zy.pulsecd Impulsion : ticks restants avant de pouvoir la relancer.
#   zy.lock    verrou de surcharge : ticks pendant lesquels poser un sceau est interdit.
#   zy.drained sur une source : 1 quand elle est épuisée.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

scoreboard players set @s zy.pulsecd 0
scoreboard players set @s zy.lock 0
scoreboard players set @e[scores={zy.drained=1..}] zy.drained 0
function zy:input/p_reset
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.cd", "fallback": "Cooldowns cleared.", "color": "aqua"}]
