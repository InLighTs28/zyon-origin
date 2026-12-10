#> zy:type/perception/erase
#
# Effacer, chaque seconde : les monstres ignorent l'être (pouvoir zy:erased, apoli:mobs_ignore) et il est
# caché (apoli:invisibility) ; il ne peut plus foncer (lenteur / pas de sprint).
#
# Exécutée en tant que le porteur effacé.
#
# Appelée par : zy:core/second

# êtres effacés : les monstres les ignorent (pouvoir zy:erased, apoli:mobs_ignore) et apoli:invisibility les cache
# les êtres effacés ne peuvent pas foncer : monstres ralentis, joueurs privés de sprint (pouvoir zy:erased)
execute unless entity @s[type=player] run effect give @s minecraft:slowness 2 1 true
effect clear @s[type=player] minecraft:invisibility
execute unless entity @s[tag=zy.ghosted] run function zy:type/perception/ghost
