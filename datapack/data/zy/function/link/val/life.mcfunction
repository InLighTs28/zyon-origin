# % of each wound this bearer sends into the network / % of its share it takes
scoreboard players operation #v1 zy.tmp = #rate zy.tmp
scoreboard players operation #v1 zy.tmp *= @s zy.i1
scoreboard players operation #v1 zy.tmp /= #k4 zy.tmp
scoreboard players operation #v2 zy.tmp = @s zy.eff
scoreboard players operation #v2 zy.tmp *= @s zy.o1
scoreboard players operation #v2 zy.tmp /= #k4 zy.tmp
