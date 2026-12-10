#> zy:multi/hack/aim
#
# Piratage en PvP : le ZyoN vise à l'Émetteur le porteur d'un autre ZyoN et reste accroupi 3 s (5 s contre un
# Pare-feu). Le compteur zy.hkp repart de zéro si la cible change.
#
# Exécutée en tant que le ZyoN, depuis link/aim.
# Notification n° 132 : « PIRATAGE ▸ GARDE LA VISÉE »
#
# Appelée par : zy:link/aim
# Scores : zy.lcard, zy.hkp, zy.uid, zy.hku, zy.food, zy.owner, zy.id, zy.a14, zy.note, zy.msg (définitions
# dans docs/GLOSSAIRE.md)

# en tant que ZyoN qui vise le porteur d'un autre ZyoN avec l'Émetteur, en mode PvP (link/aim)
scoreboard players set @s zy.lcard 0
scoreboard players operation @s zy.hkp = #hkp zy.tmp
scoreboard players operation #u zy.tmp = @e[tag=zy.lsel,limit=1] zy.uid
execute unless score @s zy.hku = #u zy.tmp run scoreboard players set @s zy.hkp 0
scoreboard players operation @s zy.hku = #u zy.tmp
execute at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,0.25,0.25],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 4 force @s
execute unless predicate zy:sneaking run scoreboard players set @s zy.hkp 0
execute unless predicate zy:sneaking run return run function zy:multi/hack/hint
execute if score @s zy.food matches ..6 run return run function zy:emitter/deny_flux
scoreboard players add @s zy.hkp 1
execute if score @s zy.hkp matches 1 run function zy:multi/hack/alert
# 3 s, 5 s contre un Pare-feu
scoreboard players set #hg zy.tmp 60
scoreboard players operation #ho zy.tmp = @e[tag=zy.lsel,limit=1] zy.owner
execute as @a[tag=zy.z] if score @s zy.id = #ho zy.tmp if score @s zy.a14 matches 1 run scoreboard players set #hg zy.tmp 100
scoreboard players operation #hm zy.tmp = @s zy.hkp
scoreboard players operation #hm zy.tmp %= #k5 zy.tmp
execute if score #hm zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:electric_spark ~ ~1 ~ 0.3 0.6 0.3 0.2 6 force
execute if score #hm zy.tmp matches 0 run playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.6
scoreboard players set @s zy.note 132
scoreboard players set @s zy.msg 6
execute if score @s zy.hkp >= #hg zy.tmp run function zy:multi/hack/done
function zy:tune/push
