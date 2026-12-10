#> zy:origin/added
#
# L'origine ZyoN vient d'être (re)donnée : initialise si besoin, puis statistiques et HUD.
#
# Exécutée en tant que le joueur, par le pouvoir zy:lifecycle.
#
# Appelée par : pouvoir lifecycle
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

execute unless score @s zy.id matches 1.. run function zy:origin/fresh
function zy:rcon/defaults
function zy:core/stats
function zy:hud/update
