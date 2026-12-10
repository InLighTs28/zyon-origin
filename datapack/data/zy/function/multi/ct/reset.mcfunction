#> zy:multi/ct/reset
#
# Le ZyoN découvre le contrat du jour : remet sa progression à zéro et l'annonce.
#
# Appelée par : zy:multi/ct/second
# Scores :
#   zy.ctday   jour du contrat suivi par ce joueur ; s'il diffère de #cday, on repart à zéro.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctp     contrat du jour : progression du joueur.
#   zy.ctd     contrat du jour : 1 quand il est rempli.

scoreboard players operation @s zy.ctday = #cday zy.ct
scoreboard players set @s zy.ctp 0
scoreboard players set @s zy.ctd 0
function zy:multi/ct/announce
