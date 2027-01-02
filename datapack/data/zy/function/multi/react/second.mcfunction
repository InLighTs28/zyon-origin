#> zy:multi/react/second
#
# Réactions aux autres origines, d'après leur comportement et non leur nom : téléporteurs → Ancre à portée
# double ; immunisés au feu → pas de feu par l'Altération ; planeurs → l'Élan laisse leur vol ; invisibles
# sous Perception → révélés.
#
# Appelée par : zy:multi/second

# en tant que ZyoN, chaque seconde : ce que changent les pouvoirs des autres origines (zy:multi/scan pose zy.xinv / zy.xfp)
# téléporteurs (vus en train de se téléporter, ou monstres qui se téléportent) et porteurs durables : portée de l'Ancre x2 (zy.far)
tag @e[tag=zy.owned,type=#zy:teleporters] add zy.far
tag @e[tag=zy.owned,tag=zy.xtp] add zy.far
# immunité au feu (pouvoir d'invulnérabilité, monstre ignifugé ou Résistance au feu) : l'Altération ne propage jamais son feu
tag @e[tag=zy.owned] remove zy.xfire
tag @e[tag=zy.owned,tag=zy.xfp] add zy.xfire
tag @e[tag=zy.owned,type=#zy:fireproof] add zy.xfire
execute as @e[tag=zy.owned,tag=!zy.xfire] if predicate zy:fx_fire_resistance run tag @s add zy.xfire
# planeurs (élytres ou pouvoir de vol) : l'Élan laisse leur vol tranquille
execute as @a[tag=zy.owned] if predicate zy:flying if entity @s[nbt={FallFlying:1b}] run tag @s add zy.glide
# êtres invisibles sous Perception : révélés (contour lumineux, tout ZyoN voit à travers)
execute as @e[tag=zy.mine,tag=zy.s5,tag=zy.xinv,tag=!zy.ghosted,tag=!zy.resist] at @s run function zy:multi/react/reveal
execute as @e[tag=zy.mine,tag=zy.s8,tag=zy.xinv,tag=!zy.ghosted,tag=!zy.resist] at @s run function zy:multi/react/reveal
