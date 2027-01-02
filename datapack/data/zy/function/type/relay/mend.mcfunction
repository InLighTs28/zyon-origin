#> zy:type/relay/mend
#
# Rend 30 s d'intégrité à un lien (120 au plus).
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:type/relay/release
# Scores :
#   zy.integ   sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.

scoreboard players add @s zy.integ 30
execute if score @s zy.integ matches 121.. run scoreboard players set @s zy.integ 120
execute at @s run particle minecraft:wax_on ~ ~1 ~ 0.3 0.5 0.3 0.5 8 normal
