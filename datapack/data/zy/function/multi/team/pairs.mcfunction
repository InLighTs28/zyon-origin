#> zy:multi/team/pairs
#
# Partenaires : deux ZyoN dont l'un fait confiance à l'autre (zy.trust = identifiant de pacte). Remplit
# zy.mate (pacte du partenaire) et zy.mid (son zy.id).
#
# Appelée par : zy:multi/global
# Scores :
#   zy.trust   partenaire de confiance : identifiant du pacte.
#   zy.mate    zy.pid du partenaire de pacte.
#   zy.mid     équipe : numéro de la paire de partenaires.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.

# Partenaires ZyoN = chacun fait confiance à l'autre (zy.trust = id du pacte). zy.mate = id de pacte du partenaire et zy.mid = son zy.id
scoreboard players reset @a zy.mate
scoreboard players reset @a zy.mid
execute as @a[tag=zy.z,scores={zy.trust=1..}] run function zy:multi/team/pair
