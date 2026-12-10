#> zy:link/net
#
# Rien en vue : carte « réseau », où seul le verrou de surcharge se règle.
#
# Appelée par : zy:link/aim
# Scores : zy.lct, zy.tch, zy.tsel, zy.ntot, zy.lop, zy.p16, zy.lsn (définitions dans docs/GLOSSAIRE.md)

# rien de visé : carte du réseau, seul le verrou de surcharge se règle
scoreboard players set @s zy.lct 9
scoreboard players set @s zy.tch 4
scoreboard players set @s zy.tsel 3
scoreboard players operation #v1 zy.tmp = @s zy.ntot
scoreboard players set #v2 zy.tmp 0
scoreboard players operation @s zy.lop = @s zy.p16
scoreboard players set @s zy.lsn 0
function zy:link/digits
function zy:tune/push
