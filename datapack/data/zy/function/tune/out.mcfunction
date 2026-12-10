#> zy:tune/out
#
# SORTIE ± un cran sur le brouillon zy.lout (canal tout-ou-rien pour la Perception).
#
# Exécutée en tant que le porteur visé.
#
# Appelée par : zy:tune/down, zy:tune/up
# Scores :
#   zy.lout    brouillon du régleur : sortie du sceau affiché, avant validation.
#   zy.lct     type du sceau affiché par le régleur (même numérotation que zy.sel).

# en tant que porteur visé : LOUT +/- un cran (25 %)
scoreboard players operation #old zy.tmp = @s zy.lout
execute if score @a[tag=zy.cur,limit=1] zy.lct matches 5 run function zy:tune/binary
execute if score @a[tag=zy.cur,limit=1] zy.lct matches 8 run function zy:tune/binary
execute unless score @a[tag=zy.cur,limit=1] zy.lct matches 5 unless score @a[tag=zy.cur,limit=1] zy.lct matches 8 run scoreboard players operation @s zy.lout += #dir zy.tmp
execute if score @s zy.lout matches ..-1 run scoreboard players set @s zy.lout 0
execute if score @s zy.lout matches 5.. run scoreboard players set @s zy.lout 4
execute if score @s zy.lout = #old zy.tmp run return run playsound zy:seal.resist player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.35 1.8
execute if score @s zy.lout matches 0 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 0.7
execute if score @s zy.lout matches 1 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 0.85
execute if score @s zy.lout matches 2 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 1.0
execute if score @s zy.lout matches 3 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 1.2
execute if score @s zy.lout matches 4 run playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.7 1.45
execute if score @s zy.lout > #old zy.tmp run particle minecraft:end_rod ~ ~1 ~ 0.2 0.4 0.2 0.06 14 force
execute if score @s zy.lout < #old zy.tmp run particle minecraft:smoke ~ ~1 ~ 0.25 0.4 0.25 0.01 6 force
