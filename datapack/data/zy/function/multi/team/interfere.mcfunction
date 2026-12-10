#> zy:multi/team/interfere
#
# Tu vises un être déjà scellé par un autre ZyoN : message d'interférence, ou « porteur du partenaire » si
# c'est ton partenaire.
#
# Exécutée en tant que l'être visé.
#
# Appelée par : zy:seal/place_check
# Scores :
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.mid     équipe : numéro de la paire de partenaires.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

# en tant qu'être déjà scellé par un autre ZyoN (seal/place_check) ; zy.cur = le ZyoN qui a essayé
scoreboard players operation #fo zy.tmp = @s zy.owner
execute if score @a[tag=zy.cur,limit=1] zy.mid = #fo zy.tmp run return run function zy:multi/team/mate_bearer
function zy:msg/foreign
execute as @a[tag=zy.z] if score @s zy.id = #fo zy.tmp run function zy:multi/team/interfered
return 0
