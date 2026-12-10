#> zy:ev/drift_ok
#
# Dérive stabilisée : sceau régénéré, Résonance, Sync.
#
# Appelée par : zy:ev/tick
# Scores :
#   zy.integ   sur un sceau : intégrité. Elle baisse sous les attaques et le sceau casse à 0.
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctp     contrat du jour : progression du joueur.

function zy:ev/clear
scoreboard players set @s zy.integ 120
scoreboard players add @a[tag=zy.cur,limit=1] zy.res 150
scoreboard players add @a[tag=zy.cur,limit=1] zy.sync 15
particle minecraft:dust{color:[0.6,0.4,1.0],scale:1.2} ~ ~1 ~ 0.4 0.8 0.4 0 30 normal
function zy:msg/drift_ok
execute if score #ctype zy.ct matches 3 run scoreboard players add @a[tag=zy.cur,limit=1] zy.ctp 1
