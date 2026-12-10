#> zy:admin/contract_new
#
# Tire tout de suite un nouveau contrat du jour.
#
# Appelée par : zy:admin/help
# Scores :
#   zy.ctday   jour du contrat suivi par ce joueur ; s'il diffère de #cday, on repart à zéro.

# op : tirer maintenant un nouveau contrat du jour
function zy:multi/ct/new
scoreboard players reset @a zy.ctday
