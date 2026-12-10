#> zy:debug/points
#
# Donne 5 points d'augmentation.
#
# Appelée par : zy:debug/help
# Scores :
#   zy.sppend  points d'augmentation à dépenser.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

scoreboard players add @s zy.sppend 5
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.pts", "fallback": "+5 augmentation points (open the skill tree).", "color": "aqua"}]
