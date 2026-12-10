#> zy:multi/react/reveal
#
# Révèle un être invisible (lueur 2 s, tag zy.revd).
#
# Appelée par : zy:multi/react/second
# Scores :
#   zy.rvt     réaction Révéler : secondes restantes de la révélation.

effect give @s minecraft:glowing 2 0 true
tag @s add zy.revd
scoreboard players set @s zy.rvt 3
particle minecraft:end_rod ~ ~1 ~ 0.3 0.6 0.3 0.02 3 normal
