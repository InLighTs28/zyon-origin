#> zy:debug/sync
#
# Met la Sync à 100.
#
# Appelée par : zy:debug/help
# Scores :
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.idle    secondes passées avec la Sync à 0 ; la Dérive ne peut être tirée qu'à partir de 60.
#   zy.dbg     affichage de debug (tableau latéral) ; ses noms sont des libellés, pas des joueurs.

scoreboard players set @s zy.sync 100
scoreboard players set @s zy.idle 0
tellraw @s ["", {"text": "▸ ", "color": "dark_aqua"}, {"translate": "zy.dbg.ok.sync", "fallback": "Synchronisation 100%.", "color": "aqua"}]
