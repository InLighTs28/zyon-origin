#> zy:seal/check_owner
#
# Si le propriétaire du sceau n'est plus connecté, retire le sceau.
#
# Exécutée en tant que le porteur.
#
# Appelée par : zy:global_second
# Scores :
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

scoreboard players operation #p zy.tmp = @s zy.owner
scoreboard players set #f zy.tmp 0
execute as @a[tag=zy.z] if score @s zy.id = #p zy.tmp run scoreboard players set #f zy.tmp 1
execute if score #f zy.tmp matches 0 run function zy:seal/clear
