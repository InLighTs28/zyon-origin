#> zy:link/bopt/t8
#
# Perception de ce porteur : passe de Révéler à Effacer (zy.s8 → zy.s5).
#
# Exécutée en tant que le porteur visé.
#
# Appelée par : zy:link/opt_do, zy:tune/opt

# Mode de Perception de ce porteur : révéler -> effacer
execute if entity @s[tag=zy.ghosted] run function zy:type/perception/clean
tag @s remove zy.s8
tag @s remove zy.fxp8
scoreboard players set #type zy.tmp 8
function zy:ring/remove_type
tag @s add zy.s5
tag @s add zy.fxp5
function zy:seal/stack
scoreboard players set #type zy.tmp 5
function zy:ring/add
particle minecraft:electric_spark ~ ~1 ~ 0.3 0.5 0.3 0.1 10 normal
playsound zy:ui.tick player @a[tag=zy.cur,limit=1] ~ ~ ~ 0.6 1.5
