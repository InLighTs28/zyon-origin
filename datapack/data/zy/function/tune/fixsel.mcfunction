#> zy:tune/fixsel
#
# Garde la jauge sélectionnée sur une jauge que ce sceau possède vraiment.
#
# Appelée par : zy:link/aim, zy:tune/click
# Scores :
#   zy.tsel    ligne choisie dans le régleur (1 entrée, 2 sortie, 3 option…).

# garder la jauge choisie sur une que ce sceau possède (1 ENTRÉE, 2 SORTIE, 3 OPTION)
function zy:tune/bits
execute unless score @s zy.tsel matches 1..3 run scoreboard players set @s zy.tsel 1
execute if score @s zy.tsel matches 1 if score #b1 zy.tmp matches 0 run scoreboard players set @s zy.tsel 2
execute if score @s zy.tsel matches 2 if score #b2 zy.tmp matches 0 run scoreboard players set @s zy.tsel 3
execute if score @s zy.tsel matches 3 if score #b4 zy.tmp matches 0 run scoreboard players set @s zy.tsel 1
execute if score @s zy.tsel matches 1 if score #b1 zy.tmp matches 0 run scoreboard players set @s zy.tsel 2
execute if score @s zy.tsel matches 2 if score #b2 zy.tmp matches 0 run scoreboard players set @s zy.tsel 3
execute if score @s zy.tsel matches 3 if score #b4 zy.tmp matches 0 run scoreboard players set @s zy.tsel 1
