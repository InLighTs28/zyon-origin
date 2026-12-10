#> zy:type/alteration/second
#
# Altération, chaque seconde : chaque porteur qui ENVOIE partage ses effets réels (même ceux d'autres mods)
# avec chaque porteur qui REÇOIT. Copie = même niveau, durée × ENTRÉE/4 × SORTIE/4 (60 s max). La source garde
# son effet ; les effets à particules cachées ne sont pas repartagés (sinon boucle).
#
# Exécutée en tant que le ZyoN.
#
# Appelée par : zy:core/second
# Scores :
#   zy.p6      option du réseau, Altération : 0 néfastes, 1 bénéfiques, 2 tous les effets.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr4     Empreinte n° 4 (Altération) : 1 si obtenue. Elle débloque ce sceau.
#   zy.o4      Altération : débit de sortie (0 à 4).
#   zy.i4      Altération : débit d'entrée (0 à 4).

# en tant que ZyoN, une fois par seconde : chaque porteur avec ENTRÉE > 0 partage les effets qu'il porte vraiment (tout effet, même moddé)
# avec chaque porteur dont SORTIE > 0. Copie = même amplificateur, temps restant x ENTRÉE/4 x SORTIE/4 (60 s au plus), particules visibles.
# La source garde son propre effet. Les effets donnés par d'autres sceaux (particules cachées) ne sont pas partagés.
scoreboard players set #rel zy.tmp 0
scoreboard players operation #amode zy.tmp = @s zy.p6
execute if score @s zy.tier matches ..4 if score #amode zy.tmp matches 1 run return 0
execute unless score @s zy.pr4 matches 1 if score #amode zy.tmp matches 1 run return 0
tag @e[tag=zy.mine,tag=zy.s4,tag=!zy.resist,scores={zy.o4=1..}] add zy.arx
execute as @e[tag=zy.mine,tag=zy.s4,scores={zy.i4=1..}] run function zy:type/alteration/source
tag @e[tag=zy.arx] remove zy.arx
execute unless score @s zy.p6 matches 1 if score @s zy.tier matches 5.. if score @s zy.pr4 matches 1 if entity @e[tag=zy.mine,tag=zy.s4,tag=!zy.lit,tag=!zy.xfire,predicate=zy:on_fire,scores={zy.i4=1..}] as @e[tag=zy.mine,tag=zy.s4,type=!player,tag=!zy.xfire,predicate=!zy:on_fire,scores={zy.o4=1..}] run function zy:type/alteration/ignite
