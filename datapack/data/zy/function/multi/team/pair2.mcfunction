#> zy:multi/team/pair2
#
# Inscrit le lien de partenaires des deux côtés.
#
# Appelée par : zy:multi/team/pair
# Scores :
#   zy.mate    zy.pid du partenaire de pacte.
#   zy.mid     équipe : numéro de la paire de partenaires.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

scoreboard players operation @s zy.mate = #me zy.tmp
scoreboard players operation @s zy.mid = #mi zy.tmp
scoreboard players operation @a[tag=zy.pme,limit=1] zy.mate = @s zy.pid
scoreboard players operation @a[tag=zy.pme,limit=1] zy.mid = @s zy.id
