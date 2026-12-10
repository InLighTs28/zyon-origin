#> zy:multi/hack/done
#
# Piratage terminé : le sceau est volé si ton réseau a la place (jamais une Transfusion), sinon le lien est
# coupé.
#
# Appelée par : zy:multi/hack/aim
# Scores : zy.hkp, zy.cost, zy.owner, zy.cap, zy.count, zy.stack, zy.id, zy.sync (définitions dans
# docs/GLOSSAIRE.md)

scoreboard players set @s zy.hkp 0
scoreboard players add @s zy.cost 30
tag @e[tag=zy.lsel,limit=1] add zy.hkt
scoreboard players operation #ho zy.tmp = @e[tag=zy.hkt,limit=1] zy.owner
# tu le prends quand ton réseau a de la place pour tous ses sceaux (jamais une Transfusion), sinon il est coupé
scoreboard players operation #room zy.tmp = @s zy.cap
scoreboard players operation #room zy.tmp -= @s zy.count
scoreboard players set #steal zy.tmp 0
execute if score #room zy.tmp >= @e[tag=zy.hkt,limit=1] zy.stack unless entity @e[tag=zy.hkt,tag=zy.s6] run scoreboard players set #steal zy.tmp 1
execute as @a[tag=zy.z] if score @s zy.id = #ho zy.tmp at @s run function zy:multi/hack/victim
execute if score #steal zy.tmp matches 1 run function zy:multi/hack/steal
execute if score #steal zy.tmp matches 0 as @e[tag=zy.hkt] at @s run function zy:multi/hack/cut
execute if score #steal zy.tmp matches 0 run function zy:multi/hack/cut_msg
tag @e[tag=zy.hkt] remove zy.hkt
scoreboard players add @s zy.sync 10
