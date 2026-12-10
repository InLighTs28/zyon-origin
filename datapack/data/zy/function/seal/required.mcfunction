#> zy:seal/required
#
# Le sceau sélectionné est-il disponible ? Pose #req à 0 (oui) ou 99 (verrouillé). Siphon et Vie sont libres
# dès le départ, les autres demandent leur Empreinte. Les appelants comparent toujours « zy.tier < #req » : 99
# n'est jamais atteint.
#
# Appelée par : zy:core/cycle_next_step, zy:core/cycle_prev_step, zy:dial/close, zy:seal/place_check
# Scores : zy.sel, zy.pr2, zy.pr3, zy.pr4, zy.pr5, zy.pr6, zy.pr7 (définitions dans docs/GLOSSAIRE.md)

# #req : 0 = ce sceau peut être choisi, 99 = verrouillé (Siphon et Vie dès le départ, les autres demandent leur Empreinte)
# Valeur par défaut « verrouillé » (99), puis chaque ligne déverrouille un cas (0). Écrire le cas par défaut
# en premier évite un « else », qui n'existe pas dans les commandes.
scoreboard players set #req zy.tmp 99
execute if score @s zy.sel matches 0..1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 2 if score @s zy.pr2 matches 1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 3 if score @s zy.pr3 matches 1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 4 if score @s zy.pr4 matches 1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 5 if score @s zy.pr5 matches 1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 6 if score @s zy.pr6 matches 1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 7 if score @s zy.pr7 matches 1 run scoreboard players set #req zy.tmp 0
execute if score @s zy.sel matches 8 if score @s zy.pr5 matches 1 run scoreboard players set #req zy.tmp 0
