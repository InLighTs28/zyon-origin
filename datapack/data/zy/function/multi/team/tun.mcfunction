#> zy:multi/team/tun
#
# Émetteur en main : marque les êtres que le rayon du régleur peut choisir. zy.tun = tes porteurs ; zy.tunm =
# ceux du partenaire (réglables) ; zy.tunx = ceux des autres en PvP (piratables).
#
# Appelée par : zy:link/aim
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.mid     équipe : numéro de la paire de partenaires.
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).

# en tant que ZyoN avec l'Émetteur en main (link/aim) : zy.tun = les êtres que le rayon peut choisir :
# tes porteurs, ceux de ton partenaire (zy.tunm, réglables) et, en PvP, ceux des autres (zy.tunx, piratables)
tag @e[tag=zy.tun] remove zy.tun
tag @e[tag=zy.tunm] remove zy.tunm
tag @e[tag=zy.tunx] remove zy.tunx
scoreboard players operation #to zy.tmp = @s zy.id
execute as @e[tag=zy.m] if score @s zy.owner = #to zy.tmp run tag @s add zy.tun
scoreboard players operation #tm zy.tmp = @s zy.mid
execute if score @s zy.mid matches 1.. as @e[tag=zy.m,tag=!zy.tun] if score @s zy.owner = #tm zy.tmp run tag @s add zy.tunm
tag @e[tag=zy.tunm] add zy.tun
execute if score #pvp zy.cfg matches 1 run tag @e[tag=zy.m,tag=!zy.tun,distance=..48] add zy.tunx
tag @e[tag=zy.tunx] add zy.tun
