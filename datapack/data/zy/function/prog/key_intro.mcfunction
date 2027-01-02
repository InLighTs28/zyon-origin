#> zy:prog/key_intro
#
# Présente une seule fois la touche de la Vue du réseau, avec l'attribution réelle du joueur.
#
# Appelée par : zy:prog/second
# Scores :
#   zy.rtk     1 quand la touche de la Vue du réseau a été présentée au joueur.

scoreboard players set @s zy.rtk 1
tellraw @s ["", {"text": "◈ ", "color": "#a569f0"}, {"translate": "zy.key.intro.a", "fallback": "Link View and quick swap use this key: ", "color": "gray"}, {"keybind": "key.origins.ternary_active", "color": "aqua"}, {"translate": "zy.key.intro.b", "fallback": ". If it is not bound, set \"Ternary active\" in Options > Controls.", "color": "gray"}]
