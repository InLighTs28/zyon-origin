#> zy:prog/key/vital
#
# Clef Écho vital : tu récupères un tiers de ce que la Vie a donné à l'allié (pouvoir zy:prog/keyheal).
#
# Appelée par : zy:prog/heal
# Scores :
#   zy.khl     clef Écho vital : soin à rendre au ZyoN (127 au plus, lu par le pouvoir zy:prog/keyheal).

# Clef Écho vital : tu es soigné d'un tiers de ce que la Vie a donné à l'allié (pouvoir zy:prog/keyheal)
scoreboard players operation #kv zy.tmp = #tot zy.tmp
scoreboard players set #c3 zy.tmp 3
scoreboard players operation #kv zy.tmp /= #c3 zy.tmp
scoreboard players operation @a[tag=zy.cur,limit=1] zy.khl += #kv zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.khl matches 128.. run scoreboard players set @a[tag=zy.cur,limit=1] zy.khl 127
