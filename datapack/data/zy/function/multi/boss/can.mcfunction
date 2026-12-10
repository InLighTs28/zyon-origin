#> zy:multi/boss/can
#
# Un événement Dérive vient d'être tiré : devient le boss du serveur s'il y a au moins 2 ZyoN connectés et
# aucun boss déjà sorti.
#
# Appelée par : zy:ev/start
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).

# un événement Dérive a été tiré (ev/start) : il devient le boss du serveur quand 2 ZyoN ou plus sont en ligne et qu'aucun boss n'est sorti
execute if score #boss zy.ct matches 1 run return 0
execute if score #bcd zy.ct matches 1.. run return 0
execute store result score #nz zy.tmp if entity @a[tag=zy.z]
execute if score #nz zy.tmp matches ..1 run return 0
return 1
