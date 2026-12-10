#> zy:type/life/heal_done
#
# Retire les tags de bits une fois le soin appliqué.
#
# Appelée par : pouvoir lifeheal
# Scores :
#   zy.lheal   1 quand le pouvoir zy:lifeheal doit soigner le ZyoN (sceau de Vie).

tag @e[tag=zy.hb128] remove zy.hb128
tag @e[tag=zy.hb64] remove zy.hb64
tag @e[tag=zy.hb32] remove zy.hb32
tag @e[tag=zy.hb16] remove zy.hb16
tag @e[tag=zy.hb8] remove zy.hb8
tag @e[tag=zy.hb4] remove zy.hb4
tag @e[tag=zy.hb2] remove zy.hb2
tag @e[tag=zy.hb1] remove zy.hb1
scoreboard players set @s zy.lheal 0
