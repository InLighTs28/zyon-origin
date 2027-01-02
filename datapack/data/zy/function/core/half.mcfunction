#> zy:core/half
#
# Travail fait toutes les demi-secondes (tick 10 et tick 20) : traction de l'Élan, état de vol plané, mise à
# jour du HUD. Les tags zy.mp*/zy.mq* d'Élan sont remis à zéro ici avant d'être recalculés.
#
# Appelée par : zy:core/second, zy:core/tick
# Scores :
#   zy.o3      Élan : débit de sortie (0 à 4).
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pr3     Empreinte n° 3 (Élan) : 1 si obtenue. Elle débloque ce sceau.
#   zy.gld     1 quand le joueur plane avec des élytres (FallFlying).

execute as @a[tag=zy.owned] run function zy:type/momentum/untag
execute as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.o3=1..}] at @s run function zy:type/momentum/drift
execute if score @s zy.tier matches 6.. if score @s zy.pr3 matches 1 if predicate zy:sneaking if predicate zy:airborne run effect give @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.o3=1..}] minecraft:levitation 1 1 true
scoreboard players set @s zy.gld 0
execute if items entity @s armor.chest minecraft:elytra if predicate zy:flying store result score @s zy.gld if entity @s[nbt={FallFlying:1b}]
function zy:hud/update
