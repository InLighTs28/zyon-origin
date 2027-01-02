#> zy:util/food
#
# Met à jour zy.food depuis le critère du jeu ; ne lit le NBT que si le critère n'a pas encore de valeur.
#
# Appelée par : zy:core/pulse_logic, zy:core/second, zy:hud/state
# Scores :
#   zy.fdc     points de faim du joueur, tenus à jour par le jeu (évite de lire son NBT).
#   zy.food    Flux du ZyoN : c'est sa barre de faim (foodLevel), de 0 à 20.

execute if score @s zy.fdc matches 0.. run return run scoreboard players operation @s zy.food = @s zy.fdc
execute store result score @s zy.food run data get entity @s foodLevel
