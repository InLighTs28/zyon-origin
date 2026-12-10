#> zy:type/perception/reveal
#
# Révéler, chaque seconde : l'être brille et perd son invisibilité.
#
# Appelée par : zy:core/second

effect give @s minecraft:glowing 2 0 true
effect clear @s minecraft:invisibility
