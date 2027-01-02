#> zy:type/life/read
#
# Lit les PV du porteur (une seule lecture par tick) : zy.dmg = PV précédents − PV actuels, puis zy.hp = PV
# actuels.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:type/life/tick
# Scores :
#   zy.vik     dernière valeur de zy.vit déjà traitée par le sceau de Vie.
#   zy.vit     cœurs du joueur en PV entiers, tenus à jour par le jeu (évite de lire son NBT).
#   zy.dmg     sur un porteur de Vie : PV perdus depuis la seconde précédente.
#   zy.hp      sur un porteur de Vie : ses PV relevés à la seconde précédente.

execute if entity @s[type=player] if score @s zy.vik = @s zy.vit run return run scoreboard players set @s zy.dmg 0
execute if entity @s[type=player] run scoreboard players operation @s zy.vik = @s zy.vit
execute store result score #h zy.tmp run data get entity @s Health 10
scoreboard players operation @s zy.dmg = @s zy.hp
scoreboard players operation @s zy.dmg -= #h zy.tmp
scoreboard players operation @s zy.hp = #h zy.tmp
