#> zy:slots/name
#
# Récupère le pseudo du joueur dans un stockage : on lui fait « lâcher » sa propre tête (table de butin
# zy:slots/head) dans un item_display, puis on lit le nom inscrit sur la tête. Astuce connue pour obtenir un
# pseudo sous forme de texte.
#
# Appelée par : zy:slots/release, zy:slots/take

# en tant que joueur : stockage zy:slots e.n = son pseudo (astuce de la tête de joueur)
# Astuce de la tête de joueur : une commande ne peut pas lire un pseudo directement. On fait tomber la tête du
# joueur (table de butin zy:slots/head) dans un item_display temporaire, puis on lit son composant
# minecraft:profile, qui contient le pseudo.
execute at @s run summon minecraft:item_display ~ ~ ~ {Tags:["zy.nm"]}
loot replace entity @e[type=minecraft:item_display,tag=zy.nm,limit=1] contents loot zy:slots/head
data modify storage zy:slots e set value {n:"?"}
data modify storage zy:slots e.n set from entity @e[type=minecraft:item_display,tag=zy.nm,limit=1] item.components."minecraft:profile".name
kill @e[type=minecraft:item_display,tag=zy.nm]
