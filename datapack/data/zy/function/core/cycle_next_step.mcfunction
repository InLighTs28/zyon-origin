#> zy:core/cycle_next_step
#
# Avance d'un cran et recommence tant que le sceau tombé dessus est verrouillé (palier ou Empreinte
# manquants). Fonction récursive : elle s'appelle elle-même avec « return run ».
#
# Appelée par : zy:core/cycle_next
# Scores :
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.

scoreboard players add @s zy.sel 1
execute if score @s zy.sel matches 8.. run scoreboard players set @s zy.sel 0
function zy:seal/required
execute if score @s zy.tier < #req zy.tmp run return run function zy:core/cycle_next_step
execute if score @s zy.sel matches 0 run function zy:msg/select/siphon
execute if score @s zy.sel matches 1 run function zy:msg/select/life
execute if score @s zy.sel matches 2 run function zy:msg/select/relay
execute if score @s zy.sel matches 3 run function zy:msg/select/momentum
execute if score @s zy.sel matches 4 run function zy:msg/select/alteration
execute if score @s zy.sel matches 5 run function zy:msg/select/erase
execute if score @s zy.sel matches 6 run function zy:msg/select/essence
execute if score @s zy.sel matches 7 run function zy:msg/select/anchor
