#> zy:multi/team/share
#
# Toutes les 2 s, à moins de 48 blocs : le partenaire le plus riche donne 1 Flux, l'autre en reçoit 0,8.
#
# Appelée par : zy:multi/second
# Scores :
#   zy.fsh     équipe : compteur pour le partage de Flux une seconde sur deux.
#   zy.mate    zy.pid du partenaire de pacte.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
#   zy.food    Flux du ZyoN : c'est sa barre de faim (foodLevel), de 0 à 20.

# toutes les 2 s, à moins de 48 blocs : le partenaire le plus riche donne 1 Flux, l'autre reçoit 0,8
scoreboard players add @s zy.fsh 1
execute if score @s zy.fsh matches ..1 run return 0
scoreboard players set @s zy.fsh 0
scoreboard players operation #mp zy.tmp = @s zy.mate
execute as @a[tag=zy.z,distance=..48] if score @s zy.pid = #mp zy.tmp run tag @s add zy.mfx
execute unless entity @a[tag=zy.mfx,limit=1] run return 0
scoreboard players operation #d zy.tmp = @s zy.food
scoreboard players operation #d zy.tmp -= @a[tag=zy.mfx,limit=1] zy.food
execute if score #d zy.tmp matches 4.. run function zy:multi/team/give
tag @a[tag=zy.mfx] remove zy.mfx
