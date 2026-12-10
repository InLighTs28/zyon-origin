#> zy:tune/bits
#
# Lit le masque des jauges (zy.tch) bit par bit (#b1 ENTRÉE, #b2 SORTIE, #b4 OPTION) avec % et /.
#
# Appelée par : zy:tune/click, zy:tune/fixsel, zy:tune/pack
# Scores :
#   zy.tch     canaux présents sur le sceau affiché, en bits (1 entrée, 2 sortie, 4 option).

scoreboard players operation #b1 zy.tmp = @s zy.tch
scoreboard players operation #b1 zy.tmp %= #2 zy.tmp
scoreboard players operation #b2 zy.tmp = @s zy.tch
scoreboard players operation #b2 zy.tmp /= #2 zy.tmp
scoreboard players operation #b2 zy.tmp %= #2 zy.tmp
scoreboard players operation #b4 zy.tmp = @s zy.tch
scoreboard players operation #b4 zy.tmp /= #k4 zy.tmp
