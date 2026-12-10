#> zy:prog/count
#
# Compte les Empreintes obtenues (zy.prn).
#
# Appelée par : zy:prog/migrate, zy:prog/print/g2, zy:prog/print/g3, zy:prog/print/g4, zy:prog/print/g5, zy:prog/print/g6, et 7 autres
# Scores : zy.prn, zy.pr2, zy.pr3, zy.pr4, zy.pr5, zy.pr6, zy.pr7 (définitions dans docs/GLOSSAIRE.md)

scoreboard players set @s zy.prn 0
execute if score @s zy.pr2 matches 1 run scoreboard players add @s zy.prn 1
execute if score @s zy.pr3 matches 1 run scoreboard players add @s zy.prn 1
execute if score @s zy.pr4 matches 1 run scoreboard players add @s zy.prn 1
execute if score @s zy.pr5 matches 1 run scoreboard players add @s zy.prn 1
execute if score @s zy.pr6 matches 1 run scoreboard players add @s zy.prn 1
execute if score @s zy.pr7 matches 1 run scoreboard players add @s zy.prn 1
