#> zy:prog/tree2
#
# Remboursement, étape 2 (une seconde plus tard) : rendre les points.
# Notification n° 183 : « ARBRE REFAIT ▸ POINTS REMBOURSÉS »
#
# Appelée par : zy:prog/second
# Scores :
#   zy.spgiven points d'augmentation déjà donnés.
#   zy.sppend  points d'augmentation à dépenser.
#   zy.trv     remboursement de l'ancien arbre : 1 étape 1 faite, 2 terminé.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @s zy.spgiven 0
scoreboard players set @s zy.sppend 0
scoreboard players set @s zy.trv 2
execute if entity @s[tag=zy.trn] run scoreboard players set @s zy.note 183
execute if entity @s[tag=zy.trn] run scoreboard players set @s zy.msg 60
tag @s remove zy.trn
