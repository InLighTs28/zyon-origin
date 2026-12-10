#> zy:multi/boss/missing
#
# La Dérive n'est plus trouvable : après 10 s, elle s'enfuit.
#
# Appelée par : zy:multi/boss/second
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).

scoreboard players add #bmiss zy.ct 1
execute if score #bmiss zy.ct matches 10.. run function zy:multi/boss/escape
