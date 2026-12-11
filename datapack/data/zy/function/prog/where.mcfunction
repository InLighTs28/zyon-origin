#> zy:prog/where
#
# Où se tient le ZyoN : #wx et #wz (blocs entiers), #wd = dimension (0 Surface, 1 Nether, 2 End, 3 autre).
# Remet #near à 0.
#
# Appelée par : zy:prog/print/tr2, zy:prog/print/tr3, zy:prog/print/tr4, zy:prog/print/tr5, zy:prog/print/tr6, zy:prog/print/tr7

# où se tient le ZyoN : #wx #wz (blocs), #wd (0 Surface, 1 Nether, 2 End, 3 autre) ; #near remis à 0
execute store result score #wx zy.tmp run data get entity @s Pos[0]
execute store result score #wz zy.tmp run data get entity @s Pos[2]
scoreboard players set #wd zy.tmp 3
scoreboard players set #near zy.tmp 0
execute if dimension minecraft:overworld run scoreboard players set #wd zy.tmp 0
execute if dimension minecraft:the_nether run scoreboard players set #wd zy.tmp 1
execute if dimension minecraft:the_end run scoreboard players set #wd zy.tmp 2
