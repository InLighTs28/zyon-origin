#> zy:type/essence/clean
#
# Retire tous les modificateurs de Transfusion du ZyoN.
#
# Appelée par : zy:core/oath_end, zy:core/remove, zy:core/sever, zy:debug/reset, zy:origin/wipe, zy:type/essence/second
# Scores :
#   zy.earm    Transfusion : bonus d'armure appliqué (en points).
#   zy.espd    Transfusion : bonus de vitesse appliqué.
#   zy.eatk    Transfusion : bonus d'attaque appliqué.
#   zy.ehp     Transfusion : bonus de PV max appliqué.

attribute @s minecraft:generic.armor modifier remove zy:essence_armor
attribute @s minecraft:generic.movement_speed modifier remove zy:essence_speed
attribute @s minecraft:generic.attack_damage modifier remove zy:essence_strength
attribute @s minecraft:generic.max_health modifier remove zy:essence_health
scoreboard players set @s zy.earm 0
scoreboard players set @s zy.espd 0
scoreboard players set @s zy.eatk 0
scoreboard players set @s zy.ehp 0
