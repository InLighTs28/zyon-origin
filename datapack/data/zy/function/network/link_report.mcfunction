#> zy:network/link_report
#
# Un sceau a cassé hors du contexte de son ZyoN : retrouve le propriétaire pour le prévenir.
#
# Appelée par : zy:ring/follow
# Scores :
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

scoreboard players operation #own zy.tmp = @s zy.owner
execute as @a[tag=zy.z] if score @s zy.id = #own zy.tmp at @s run function zy:network/link_cut
