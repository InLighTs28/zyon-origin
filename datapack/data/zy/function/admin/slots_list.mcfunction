#> zy:admin/slots_list
#
# Affiche les places prises et leurs titulaires.
#
# Appelée par : zy:admin/help
# Scores :
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

# op : places prises et leurs titulaires
tellraw @s ["", {"translate": "zy.mp.admin.slots", "fallback": "ZyoN places: %s held / %s (0 = no limit)", "color": "aqua", "with": [{"score": {"name": "#held", "objective": "zy.slot"}}, {"score": {"name": "#slots", "objective": "zy.cfg"}}]}, "\n", {"translate": "zy.mp.admin.holders", "fallback": "Holders (online or not): ", "color": "gray"}, {"nbt": "names[].n", "storage": "zy:slots", "separator": ", ", "color": "white"}]
