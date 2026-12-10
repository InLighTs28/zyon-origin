#> zy:admin/pvp_off
#
# Fin du mode PvP : le pacte redevient obligatoire.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

scoreboard players set #pvp zy.cfg 0
tellraw @s {"translate":"zy.admin.pvp_off","fallback":"ZyoN: PvP mode OFF, players must crouch to accept a seal.","color":"aqua"}
