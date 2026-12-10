#> zy:tune/in
#
# ENTRÉE ± un cran (0 à 4 = 0 à 100 %) sur le brouillon zy.lin.
#
# Exécutée en tant que le porteur visé.
#
# Appelée par : zy:tune/down, zy:tune/up
# Scores :
#   zy.lin     brouillon du régleur : entrée du sceau affiché, avant validation.

# en tant que porteur visé : LIN +/- un cran (25 %)
scoreboard players operation #old zy.tmp = @s zy.lin
scoreboard players operation @s zy.lin += #dir zy.tmp
execute if score @s zy.lin matches ..-1 run scoreboard players set @s zy.lin 0
execute if score @s zy.lin matches 5.. run scoreboard players set @s zy.lin 4
execute if score @s zy.lin = #old zy.tmp run return run playsound zy:seal.resist player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.35 1.8
execute if score @s zy.lin matches 0 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 0.7
execute if score @s zy.lin matches 1 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 0.85
execute if score @s zy.lin matches 2 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 1.0
execute if score @s zy.lin matches 3 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 1.2
execute if score @s zy.lin matches 4 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 1.45
execute if score @s zy.lin > #old zy.tmp run particle minecraft:reverse_portal ~ ~1 ~ 0.3 0.5 0.3 0.6 14 force
execute if score @s zy.lin < #old zy.tmp run particle minecraft:smoke ~ ~1 ~ 0.25 0.4 0.25 0.01 6 force
