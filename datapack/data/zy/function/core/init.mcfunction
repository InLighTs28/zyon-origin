#> zy:core/init
#
# Premier passage d'un nouveau ZyoN : lui donne un identifiant unique (zy.id), sa Résonance et son sceau de
# départ.
#
# Appelée par : zy:core/begin, zy:origin/fresh
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.
#   zy.tierold palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée.

scoreboard players add #next zy.id 1
scoreboard players operation @s zy.id = #next zy.id
scoreboard players add @s zy.res 0
scoreboard players set @s zy.sel 1
scoreboard players set @s zy.tierold 0
function zy:adv/init
