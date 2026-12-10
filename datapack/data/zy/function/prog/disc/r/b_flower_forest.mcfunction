#> zy:prog/disc/r/b_flower_forest
#
# Récompense de l'avancement caché zy:disc/b_flower_forest (première visite de ce biome rare) : seul un ZyoN
# la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.disc    nombre de découvertes (biomes rares et structures).

# récompense d'une découverte (avancement zy:disc/...) : seul un ZyoN la touche, un autre joueur pourra la toucher plus tard
execute unless entity @s[tag=zy.z] run return run advancement revoke @s only zy:disc/b_flower_forest
scoreboard players set #rw zy.tmp 400
tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.disc.found", "fallback": "Discovery:", "color": "gray"}, {"text": " "}, {"translate": "zy.disc.flower_forest", "fallback": "Flower forest", "color": "white"}, {"text": "  +400 ", "color": "#a569f0"}, {"translate": "zy.disc.res", "fallback": "Resonance", "color": "#a569f0"}]
function zy:prog/disc/b
