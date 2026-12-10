#> zy:seal/clear_if_empty
#
# Nettoie l'être s'il ne porte plus aucun sceau.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)

execute unless entity @s[tag=zy.s0] unless entity @s[tag=zy.s1] unless entity @s[tag=zy.s2] unless entity @s[tag=zy.s3] unless entity @s[tag=zy.s4] unless entity @s[tag=zy.s5] unless entity @s[tag=zy.s6] unless entity @s[tag=zy.s7] unless entity @s[tag=zy.s8] run function zy:seal/clear
