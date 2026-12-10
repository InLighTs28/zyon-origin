#> zy:admin/slots
#
# Fixe le nombre de places ZyoN du serveur : /function zy:admin/slots {n:3} (0 = illimité). Fonction à macro :
# l'argument entre accolades remplace $(n).
#
# Appelée par : zy:admin/help
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.

# op : /function zy:admin/slots {n:3}  (0 = sans limite). Équivaut à /scoreboard players set #slots zy.cfg <n>
$scoreboard players set #slots zy.cfg $(n)
tellraw @s ["", {"translate": "zy.mp.admin.slots", "fallback": "ZyoN places: %s held / %s (0 = no limit)", "color": "aqua", "with": [{"score": {"name": "#held", "objective": "zy.slot"}}, {"score": {"name": "#slots", "objective": "zy.cfg"}}]}, "\n", {"translate": "zy.mp.admin.holders", "fallback": "Holders (online or not): ", "color": "gray"}, {"nbt": "names[].n", "storage": "zy:slots", "separator": ", ", "color": "white"}]
