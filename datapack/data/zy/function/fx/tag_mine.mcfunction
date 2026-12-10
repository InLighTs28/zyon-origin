#> zy:fx/tag_mine
#
# Marque (zy.fxt) les sceaux actifs du joueur pour un effet visuel.
#
# Appelée par : pouvoir fx/ambient
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.

scoreboard players operation #o zy.tmp = @s zy.id
execute as @e[tag=zy.m,tag=!zy.dormant] if score @s zy.owner = #o zy.tmp run tag @s add zy.fxt
