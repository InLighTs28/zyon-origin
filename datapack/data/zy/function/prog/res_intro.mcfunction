#> zy:prog/res_intro
#
# Présente la Résonance au joueur, une seule fois, quand elle bouge pour la première fois.
#
# Appelée par : zy:prog/second
# Scores :
#   zy.rtu     1 quand la Résonance a été présentée au joueur (une seule fois).
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.

scoreboard players set @s zy.rtu 1
tellraw @s ["", {"text": "◈ ", "color": "#a569f0"}, {"translate": "zy.res.intro", "fallback": "Something wakes in your network: Resonance, its memory. Every link that serves, every place you discover feeds it (right arc). When the arc is full, the network grows.", "color": "gray"}]
playsound zy:net.hum player @s ~ ~ ~ 0.7 1.6
