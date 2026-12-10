#> zy:multi/ct/rew
#
# Calcule la récompense du contrat : base + 300 par palier (#rw).
#
# Appelée par : zy:multi/ct/announce, zy:multi/ct/done, zy:multi/ct/status
# Scores :
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).

# #rw = récompense du jour pour ce ZyoN : base + 300 par palier
scoreboard players set #k zy.tmp 300
scoreboard players operation #rw zy.tmp = @s zy.tier
scoreboard players operation #rw zy.tmp *= #k zy.tmp
scoreboard players operation #rw zy.tmp += #crew zy.ct
