#> zy:prog/disc/r/s_desert_pyramid
#
# Récompense de l'avancement caché zy:disc/s_desert_pyramid (première visite de cette structure) : seul un
# ZyoN la touche ; pour un autre joueur, l'avancement est retiré pour pouvoir revenir plus tard.
#
# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)
# Scores :
#   zy.disc    nombre de découvertes (biomes rares et structures).

# récompense d'une découverte (avancement zy:disc/...) : seul un ZyoN la touche, un autre joueur pourra la toucher plus tard
execute unless entity @s[tag=zy.z] run return run advancement revoke @s only zy:disc/s_desert_pyramid
scoreboard players set #rw zy.tmp 800
tellraw @s ["", {"text": "◇ ", "color": "#a569f0"}, {"translate": "zy.disc.found", "fallback": "Discovery:", "color": "gray"}, {"text": " "}, {"translate": "zy.disc.desert_pyramid", "fallback": "Desert pyramid", "color": "white"}, {"text": "  +800 ", "color": "#a569f0"}, {"translate": "zy.disc.res", "fallback": "Resonance", "color": "#a569f0"}]
function zy:prog/disc/s
