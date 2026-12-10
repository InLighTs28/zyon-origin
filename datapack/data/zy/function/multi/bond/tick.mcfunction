#> zy:multi/bond/tick
#
# Porteur lié pour de bon, chaque seconde : compte le temps passé ensemble (zy.lres) et donne Chance (10 min),
# Célérité (1 h), Héros du village (4 h).
#
# Exécutée en tant que le porteur lié, depuis multi/second.
#
# Appelée par : zy:multi/second
# Scores :
#   zy.lres    lien durable : secondes passées près du ZyoN lié.
#   zy.lbl     lien durable : niveau atteint (0 à 2).

# en tant que porteur durable scellé par son ZyoN (zy.cur), chaque seconde
tag @s add zy.far
scoreboard players add @s zy.lres 1
scoreboard players set #bl zy.tmp 0
execute if score @s zy.lres matches 600.. run scoreboard players set #bl zy.tmp 1
execute if score @s zy.lres matches 3600.. run scoreboard players set #bl zy.tmp 2
execute if score @s zy.lres matches 14400.. run scoreboard players set #bl zy.tmp 3
execute unless score @s zy.lbl matches 0.. run scoreboard players set @s zy.lbl 0
execute if score #bl zy.tmp > @s zy.lbl run function zy:multi/bond/level
scoreboard players operation @s zy.lbl = #bl zy.tmp
effect give @s[scores={zy.lbl=1..}] minecraft:luck 3 0 true
effect give @s[scores={zy.lbl=2..}] minecraft:haste 3 0 true
effect give @s[scores={zy.lbl=3..}] minecraft:hero_of_the_village 3 0 true
