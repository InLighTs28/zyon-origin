#> zy:prog/siph_res
#
# Résonance tirée d'une source de Siphon, réduite par l'usure : #g × (100 − usure %) / 100.
#
# Exécutée en tant que la source.
#
# Appelée par : zy:type/siphon/second
# Scores :
#   zy.sdim    usure du Siphon, en pour cent : réduit la Résonance qu'il donne.
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.sgs     Résonance venue du Siphon pendant la minute.
#   zy.sact    1 si le Siphon a donné du Flux pendant cette seconde.

# en tant que source de Siphon : Résonance = #g x (100 - usure %) / 100
scoreboard players operation #rg zy.tmp = #g zy.tmp
scoreboard players set #sw zy.tmp 100
scoreboard players operation #sw zy.tmp -= @a[tag=zy.cur,limit=1] zy.sdim
scoreboard players operation #rg zy.tmp *= #sw zy.tmp
scoreboard players operation #rg zy.tmp /= #100 zy.tmp
scoreboard players operation @a[tag=zy.cur,limit=1] zy.res += #rg zy.tmp
scoreboard players operation @a[tag=zy.cur,limit=1] zy.sgs += #rg zy.tmp
scoreboard players set @a[tag=zy.cur,limit=1] zy.sact 1
