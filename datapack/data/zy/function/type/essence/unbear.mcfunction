#> zy:type/essence/unbear
#
# Le sceau est parti : rend au porteur ce que la Transfusion et l'Élan lui avaient pris.
#
# Exécutée en tant que l'ancien porteur.
#
# Appelée par : zy:seal/clear
# Scores :
#   zy.xg      sur un porteur de Transfusion : gain en cours à reverser au ZyoN.
#   zy.mg      sur un porteur d'Élan : vitesse prise au porteur, à rendre au ZyoN.

# le sceau a disparu : rendre ce que la Transfusion et l'Élan ont pris ou donné
attribute @s minecraft:generic.armor modifier remove zy:tx_armor
attribute @s minecraft:generic.attack_damage modifier remove zy:tx_attack
attribute @s minecraft:generic.max_health modifier remove zy:tx_health
attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_drain
scoreboard players set @s zy.xg 0
scoreboard players set @s zy.mg 0
