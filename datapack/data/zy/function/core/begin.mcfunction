#> zy:core/begin
#
# Ouvre le « contexte » d'un ZyoN. Pose le tag zy.cur sur lui, zy.owned sur toutes les entités qu'il a
# scellées et zy.mine sur celles qui sont actives (pas en sommeil). Ensuite, n'importe quelle fonction peut
# écrire @e[tag=zy.mine] au lieu de recomparer les identifiants. Toujours fermé par zy:core/end : c'est un
# couple ouvrir / fermer, comme des parenthèses.
#
# Exécutée en tant que le joueur ZyoN.
#
# Appelée par : zy:core/pulse, zy:core/remove, zy:core/sever, zy:core/tick, zy:debug/collapse, zy:debug/event, et 9 autres
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.p3      option du réseau, Vie : 0 liée (tu envoies et tu reçois), 1 isolée = sens unique (tu envoies tes blessures, tu ne reçois rien).

# Patron du contexte : on pose des tags une fois ici, puis toutes les fonctions appelées jusqu'à core/end les
# lisent. C'est bien moins cher que de comparer zy.owner à zy.id dans chaque fonction.
tag @s add zy.cur
execute unless score @s zy.id matches 1.. run function zy:core/init
scoreboard players operation #o zy.tmp = @s zy.id
function zy:core/stats
execute unless score @s zy.pid matches 1.. run function zy:pact/pid
# Comparer deux scores : « if score A = B ». Ici, chaque entité scellée dont le propriétaire vaut
# l'identifiant du ZyoN en cours reçoit le tag zy.owned.
execute as @e[tag=zy.m] if score @s zy.owner = #o zy.tmp run tag @s add zy.owned
tag @e[tag=zy.owned,tag=!zy.dormant] add zy.mine
execute if score @s zy.p3 matches 1 run tag @s add zy.iso
