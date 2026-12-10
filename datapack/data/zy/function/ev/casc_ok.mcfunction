#> zy:ev/casc_ok
#
# Cascade réussie : tous les sceaux régénérés, gros bonus.
#
# Appelée par : zy:ev/casc_hit
# Scores :
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.gain    Flux à rendre au ZyoN au prochain passage du pouvoir zy:engine.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.integ   sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctp     contrat du jour : progression du joueur.

scoreboard players add @s zy.res 500
scoreboard players add @s zy.gain 60
scoreboard players add @s zy.sync 40
scoreboard players set @e[tag=zy.mine] zy.integ 120
function zy:msg/casc_ok
execute if score #ctype zy.ct matches 3 run scoreboard players add @a[tag=zy.cur,limit=1] zy.ctp 1
