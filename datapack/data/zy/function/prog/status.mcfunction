#> zy:prog/status
#
# /trigger zy.cfg set 8 : bilan de progression dans le chat.
#
# Appelée par : zy:cfg/run
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).
#   zy.prn     nombre d'Empreintes obtenues.
#   zy.disc    nombre de découvertes (biomes rares et structures).
#   zy.sdim    usure du Siphon, en pour cent : réduit la Résonance qu'il donne.
#   zy.hlt     Empreinte de la Transfusion : dixièmes de PV soignés aux alliés (1000 = une trace, remis à 0 ensuite).

# trigger zy.cfg 8 (avec l'onglet des Empreintes)
tellraw @s ["", {"translate": "zy.pr.st.title", "fallback": "━━ PROGRESSION ━━", "color": "aqua", "bold": true}, "\n", {"translate": "zy.pr.st.prints", "fallback": "Prints", "color": "gray"}, " ", {"score": {"name": "@s", "objective": "zy.prn"}, "color": "white"}, {"text": " / 6   ", "color": "white"}, {"translate": "zy.pr.st.disc", "fallback": "Discoveries", "color": "gray"}, " ", {"score": {"name": "@s", "objective": "zy.disc"}, "color": "white"}, {"text": " / 28", "color": "white"}, "\n", {"translate": "zy.pr.st.wear", "fallback": "Siphon wear (its Resonance)", "color": "gray"}, " -", {"score": {"name": "@s", "objective": "zy.sdim"}, "color": "white"}, {"text": " %", "color": "white"}, "   ", {"translate": "zy.pr.st.heal", "fallback": "Life healing given to allies since the last trace (HP ×10)", "color": "gray"}, " ", {"score": {"name": "@s", "objective": "zy.hlt"}, "color": "white"}]
