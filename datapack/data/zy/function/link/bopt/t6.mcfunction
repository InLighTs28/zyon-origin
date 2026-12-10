#> zy:link/bopt/t6
#
# Transfusion de ce porteur : statistique cédée, armure, attaque ou PV max (palier 6 et Empreinte).
#
# Exécutée en tant que le porteur visé.
#
# Appelée par : zy:link/opt_do, zy:tune/opt
# Scores :
#   zy.xs      sur un porteur de Transfusion : son modificateur, en centièmes (négatif = il perd).
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr6     Empreinte n° 6 (Vie) : 1 si obtenue. Elle débloque ce sceau.

# Statistique de Transfusion de ce porteur : 0 armure, 1 attaque, 2 PV max (palier 6)
scoreboard players operation @s zy.xs += #dir zy.tmp
execute if score @s zy.xs matches 2 if score @a[tag=zy.cur,limit=1] zy.tier matches ..5 if score #dir zy.tmp matches 1 run scoreboard players set @s zy.xs 0
execute if score @s zy.xs matches 2 unless score @a[tag=zy.cur,limit=1] zy.pr6 matches 1 if score #dir zy.tmp matches 1 run scoreboard players set @s zy.xs 0
execute if score @s zy.xs matches 3.. run scoreboard players set @s zy.xs 0
execute if score @s zy.xs matches ..-1 if score @a[tag=zy.cur,limit=1] zy.tier matches ..5 run scoreboard players set @s zy.xs 1
execute if score @s zy.xs matches ..-1 unless score @a[tag=zy.cur,limit=1] zy.pr6 matches 1 run scoreboard players set @s zy.xs 1
execute if score @s zy.xs matches ..-1 run scoreboard players set @s zy.xs 2
scoreboard players set #new zy.tmp 0
function zy:type/essence/bset
particle minecraft:wax_on ~ ~1 ~ 0.3 0.5 0.3 0.5 10 normal
playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.6 1.5
