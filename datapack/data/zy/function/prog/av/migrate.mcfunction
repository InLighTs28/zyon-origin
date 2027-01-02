#> zy:prog/av/migrate
#
# Une seule fois par ZyoN (zy.avv) : donne les étapes des paliers déjà atteints, pour que personne ne perde de
# palier.
#
# Appelée par : zy:prog/second
# Scores : zy.avv, zy.tier, zy.av2, zy.av3, zy.av4, zy.av5, zy.av6, zy.av7 (définitions dans
# docs/GLOSSAIRE.md)

# en tant que ZyoN, une seule fois (zy.avv) : les étapes du palier qu'il a déjà, pour que personne ne perde de palier
execute if score @s zy.tier matches 2.. run scoreboard players set @s zy.av2 1
execute if score @s zy.tier matches 3.. run scoreboard players set @s zy.av3 1
execute if score @s zy.tier matches 4.. run scoreboard players set @s zy.av4 1
execute if score @s zy.tier matches 5.. run scoreboard players set @s zy.av5 1
execute if score @s zy.tier matches 6.. run scoreboard players set @s zy.av6 1
execute if score @s zy.tier matches 7.. run scoreboard players set @s zy.av7 1
scoreboard players set @s zy.avv 1
