#> zy:multi/second
#
# Multijoueur, chaque seconde, pour un ZyoN : réactions aux autres origines, liens durables, partage de Flux
# avec le partenaire, contrat du jour.
#
# Exécutée en tant que le ZyoN, contexte de core/second ouvert.
#
# Appelée par : zy:core/second
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).
#   zy.lbo     lien durable : zy.pid du ZyoN auquel ce joueur est lié.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
#   zy.mate    zy.pid du partenaire de pacte.

# en tant que ZyoN, chaque seconde (core/second : tags zy.cur et zy.owned / zy.mine posés)
scoreboard players add @s zy.prof 0
tag @e[tag=zy.owned] remove zy.far
tag @e[tag=zy.owned] remove zy.glide
function zy:multi/react/second
execute as @a[tag=zy.owned,tag=!zy.z] if score @s zy.lbo = @a[tag=zy.cur,limit=1] zy.pid run function zy:multi/bond/tick
execute if score @s zy.mate matches 1.. run function zy:multi/team/share
function zy:multi/ct/second
