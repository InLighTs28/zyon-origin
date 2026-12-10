#> zy:admin/pvp_on
#
# Mode PvP : les joueurs peuvent être scellés sans pacte, et piratés.
#
# Appelée par : pouvoir lore/network, zy:admin/help
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

# op seulement : les joueurs peuvent être scellés sans s'accroupir (serveurs PvP)
scoreboard players set #pvp zy.cfg 1
tellraw @s {"translate":"zy.admin.pvp_on","fallback":"ZyoN: PvP mode ON, players can be sealed without consent.","color":"red"}
