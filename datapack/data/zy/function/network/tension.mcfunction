#> zy:network/tension
#
# Tension de chaque lien selon la distance au ZyoN, par tiers de portée. Macro : $(t1), $(t2).
#
# Appelée par : zy:network/links
# Scores :
#   zy.ten     sur un sceau : tension du lien, de 0 (proche) à 2 (tendu). Une rupture tendue frappe plus fort.

scoreboard players set @e[tag=zy.live,tag=!zy.cur] zy.ten 0
$scoreboard players set @e[tag=zy.live,tag=!zy.cur,distance=$(t1)..] zy.ten 1
$scoreboard players set @e[tag=zy.live,tag=!zy.cur,distance=$(t2)..] zy.ten 2
