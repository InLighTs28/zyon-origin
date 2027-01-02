#> zy:network/signal
#
# Force du signal d'un porteur : baisse de 20 % par saut (10 % avec l'augmentation Antenne).
#
# Appelée par : zy:network/links
# Scores :
#   zy.a6      augmentation « Amplificateur » : rang acheté (0 = non prise).
#   zy.sig     sur un sceau : force du signal, en pourcentage (baisse avec les sauts et la distance).
#   zy.hop     sur un sceau : nombre de sauts jusqu'au ZyoN dans le réseau (1 = relié directement).
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.
#   zy.sigmin  sur le ZyoN : signal le plus faible de son réseau, affiché par le HUD.

scoreboard players set #k zy.tmp 20
execute if score @a[tag=zy.cur,limit=1] zy.a6 matches 1 run scoreboard players set #k zy.tmp 10
scoreboard players operation @s zy.sig = @s zy.hop
scoreboard players operation @s zy.sig *= #k zy.tmp
scoreboard players operation @s zy.sig *= #m1 zy.tmp
scoreboard players add @s zy.sig 100
execute if score @s zy.ten matches 1 run scoreboard players remove @s zy.sig 5
execute if score @s zy.ten matches 2 run scoreboard players remove @s zy.sig 15
execute if score @s zy.sig matches ..39 run scoreboard players set @s zy.sig 40
execute if score @s zy.sig matches 101.. run scoreboard players set @s zy.sig 100
execute if score @s zy.sig < @a[tag=zy.cur,limit=1] zy.sigmin run scoreboard players operation @a[tag=zy.cur,limit=1] zy.sigmin = @s zy.sig
