#> zy:admin/slots_reset
#
# Oublie toutes les places puis en donne une à chaque ZyoN connecté.
#
# Appelée par : zy:admin/help
# Scores :
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

# op : oublier toutes les places, puis en donner une à chaque ZyoN en ligne (même au-delà de la limite)
scoreboard players reset * zy.slot
scoreboard players set #held zy.slot 0
data modify storage zy:slots names set value []
execute as @a[tag=zy.z] run function zy:slots/take
tellraw @s ["", {"translate": "zy.mp.admin.reset", "fallback": "ZyoN places recounted from the ZyoN online now.", "color": "green"}]
tellraw @s ["", {"translate": "zy.mp.admin.slots", "fallback": "ZyoN places: %s held / %s (0 = no limit)", "color": "aqua", "with": [{"score": {"name": "#held", "objective": "zy.slot"}}, {"score": {"name": "#slots", "objective": "zy.cfg"}}]}, "\n", {"translate": "zy.mp.admin.holders", "fallback": "Holders (online or not): ", "color": "gray"}, {"nbt": "names[].n", "storage": "zy:slots", "separator": ", ", "color": "white"}]
