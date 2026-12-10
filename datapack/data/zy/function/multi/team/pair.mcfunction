#> zy:multi/team/pair
#
# Cherche le partenaire de ce ZyoN.
#
# Appelée par : zy:multi/team/pairs
# Scores :
#   zy.trust   partenaire de confiance : identifiant du pacte.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

scoreboard players operation #t zy.tmp = @s zy.trust
scoreboard players operation #me zy.tmp = @s zy.pid
scoreboard players operation #mi zy.tmp = @s zy.id
tag @s add zy.pme
execute as @a[tag=zy.z,tag=!zy.pme] if score @s zy.pid = #t zy.tmp run function zy:multi/team/pair2
tag @s remove zy.pme
