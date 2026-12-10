#> zy:prog/tree1
#
# L'arbre d'augmentations a changé de forme : remboursement unique, étape 1 (vider l'arbre).
#
# Appelée par : zy:prog/second
# Scores :
#   zy.spgiven points d'augmentation déjà donnés.
#   zy.spreset 1 quand l'arbre doit être remis à zéro (points rendus).
#   zy.sppend  points d'augmentation à dépenser.
#   zy.trv     remboursement de l'ancien arbre : 1 étape 1 faite, 2 terminé.

# l'arbre d'augmentations a changé de forme : le rembourser une fois (étape 1 : vider l'arbre, étape 2 dans prog/second : rendre les points)
execute if score @s zy.spgiven matches 1.. run tag @s add zy.trn
scoreboard players set @s zy.spreset 1
scoreboard players set @s zy.sppend 0
scoreboard players set @s zy.trv 1
