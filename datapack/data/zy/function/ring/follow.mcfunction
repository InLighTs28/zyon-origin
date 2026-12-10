#> zy:ring/follow
#
# Chaque tick, l'anneau suit son porteur. Chemin rapide : l'anneau CHEVAUCHE son porteur (ride), la
# vérification du lien, le recalage en hauteur (deux lectures NBT) et le masquage ne se font alors qu'un tick
# sur 5, décalé selon zy.uid pour étaler la charge. Un anneau qui grandit ou se pose, ou qui suit un joueur
# par téléportation (pas de ride possible), travaille à chaque tick. Si le porteur a perdu son sceau, l'anneau
# est retiré.
#
# Exécutée en tant que chaque anneau, depuis zy:tick.
#
# Appelée par : zy:tick
# Scores :
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
#   zy.t       horloge : #t compte les ticks de 0 à 19, puis global_second s'exécute.
#   zy.age     sur un anneau ou un effet : âge ou durée restante en ticks.
#   zy.layer   sur un sceau : sa couche dans la pile de l'entité (1 = la plus proche du corps).

execute if entity @s[tag=zy.dying] run return run function zy:ring/dying
scoreboard players operation #u zy.tmp = @s zy.uid
# #lk : 2 = monté sur son porteur (chemin rapide, sans recherche d'entité) · 1 = trouvé par recherche · 0 = porteur disparu
scoreboard players set #lk zy.tmp 0
scoreboard players set #rid zy.tmp 0
execute on vehicle run scoreboard players set #rid zy.tmp 1
scoreboard players operation #rf zy.tmp = #t zy.t
scoreboard players operation #rf zy.tmp += @s zy.uid
scoreboard players operation #rf zy.tmp %= #k5 zy.tmp
execute if score #rid zy.tmp matches 1 unless score #rf zy.tmp matches 0 unless score @s zy.age matches -20.. run return 0
execute if score #rid zy.tmp matches 1 on vehicle if entity @s[tag=zy.m] if score @s zy.uid = #u zy.tmp run scoreboard players set #lk zy.tmp 2
execute if score #lk zy.tmp matches 2 on vehicle run tag @s add zy.linked
execute if score #lk zy.tmp matches 0 as @e[tag=zy.m] if score @s zy.uid = #u zy.tmp run tag @s add zy.linked
execute if score #lk zy.tmp matches 0 if entity @e[tag=zy.linked,limit=1] run scoreboard players set #lk zy.tmp 1
execute if score #lk zy.tmp matches 0 if score @s zy.layer matches ..1 run function zy:network/link_report
execute if score #lk zy.tmp matches 0 run return run kill @s
execute if score #rid zy.tmp matches 0 run function zy:ring/loose
execute if score #rid zy.tmp matches 1 if score #t zy.t matches 0..19 run function zy:ring/seat
scoreboard players remove @s[scores={zy.age=1..}] zy.age 1
execute if score @s zy.age matches 0 run function zy:ring/grow
scoreboard players remove @s[scores={zy.age=-20..-1}] zy.age 1
execute if score @s zy.age matches -6 run function zy:ring/settle
scoreboard players set #s5 zy.tmp 0
execute if score #lk zy.tmp matches 2 on vehicle if entity @s[tag=zy.s5] run scoreboard players set #s5 zy.tmp 1
execute if score #lk zy.tmp matches 1 if entity @e[tag=zy.linked,tag=zy.s5,limit=1] run scoreboard players set #s5 zy.tmp 1
execute if score #s5 zy.tmp matches 1 unless entity @s[tag=zy.hidden] run function zy:ring/hide
execute if score #s5 zy.tmp matches 0 if entity @s[tag=zy.hidden] run function zy:ring/show
execute if score #lk zy.tmp matches 2 on vehicle run tag @s remove zy.linked
execute if score #lk zy.tmp matches 1 run tag @e[tag=zy.linked] remove zy.linked
