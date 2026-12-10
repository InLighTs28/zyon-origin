#> zy:emitter/try
#
# Tentative de tir : refuse si la main n'est pas chargée, s'il n'y a plus de paquet ou si le Flux est trop bas
# ; sinon consomme un paquet et tire.
#
# Appelée par : zy:emitter/tick
# Scores :
#   zy.charge  1 pendant qu'un toucher chargé est armé.
#   zy.epk     paquets chargés dans l'Émetteur.
#   zy.food    Flux du ZyoN : c'est sa barre de faim (foodLevel), de 0 à 20.
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.

tag @s add zy.cur
execute unless score @s zy.charge matches 1.. run return run function zy:emitter/deny_charge
execute unless score @s zy.epk matches 1.. run return run function zy:emitter/deny_empty
execute if score @s zy.food matches ..6 run return run function zy:emitter/deny_flux
scoreboard players remove @s zy.epk 1
scoreboard players operation @s zy.cost += #ecost zy.tmp
function zy:emitter/fire
tag @s remove zy.cur
