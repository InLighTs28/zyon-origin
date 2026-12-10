#> zy:emitter/tick
#
# Émetteur, à chaque tick : en main principale c'est le régleur (clic droit = jauge suivante), en main
# secondaire le lanceur (clic droit = tirer un paquet). Gère aussi la recharge des paquets et l'affichage.
#
# Exécutée en tant que chaque ZyoN, depuis core/tick.
#
# Appelée par : zy:core/tick
# Scores :
#   zy.mtier   niveau de l'Émetteur tenu en main principale (0 = aucun).
#   zy.use     clics droits avec un champignon biscornu sur bâton (l'objet de base de l'Émetteur).
#   zy.etier   niveau de l'Émetteur tenu en main secondaire (0 = aucun, 1 à 4 = Mk I à IV).
#   zy.epk     paquets chargés dans l'Émetteur.

# pour chaque joueur ZyoN, chaque tick (core/tick)
function zy:emitter/tier
# main principale = régleur : le clic droit choisit la jauge, il ne lance jamais rien
execute if score @s zy.mtier matches 1.. if score @s zy.use matches 1.. run function zy:tune/click
execute if score @s zy.mtier matches 1.. run scoreboard players set @s zy.use 0
execute if score @s zy.etier matches 0 run return run function zy:emitter/none
execute if score @s zy.etier matches 1 run scoreboard players set #emax zy.tmp 2
execute if score @s zy.etier matches 1 run scoreboard players set #erec zy.tmp 200
execute if score @s zy.etier matches 1 run scoreboard players set #erng zy.tmp 12
execute if score @s zy.etier matches 1 run scoreboard players set #ecost zy.tmp 20
execute if score @s zy.etier matches 2 run scoreboard players set #emax zy.tmp 3
execute if score @s zy.etier matches 2 run scoreboard players set #erec zy.tmp 160
execute if score @s zy.etier matches 2 run scoreboard players set #erng zy.tmp 16
execute if score @s zy.etier matches 2 run scoreboard players set #ecost zy.tmp 20
execute if score @s zy.etier matches 3 run scoreboard players set #emax zy.tmp 3
execute if score @s zy.etier matches 3 run scoreboard players set #erec zy.tmp 140
execute if score @s zy.etier matches 3 run scoreboard players set #erng zy.tmp 20
execute if score @s zy.etier matches 3 run scoreboard players set #ecost zy.tmp 15
execute if score @s zy.etier matches 4 run scoreboard players set #emax zy.tmp 4
execute if score @s zy.etier matches 4 run scoreboard players set #erec zy.tmp 100
execute if score @s zy.etier matches 4 run scoreboard players set #erng zy.tmp 24
execute if score @s zy.etier matches 4 run scoreboard players set #ecost zy.tmp 10
execute unless score @s zy.epk matches 0.. run scoreboard players operation @s zy.epk = #emax zy.tmp
execute if score @s zy.epk > #emax zy.tmp run scoreboard players operation @s zy.epk = #emax zy.tmp
execute if score @s zy.epk < #emax zy.tmp run function zy:emitter/recharge
execute if score @s zy.use matches 1.. run function zy:emitter/try
scoreboard players set @s zy.use 0
function zy:emitter/ui
