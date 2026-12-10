#> zy:seal/shatter_logic
#
# Rien de visé = tout dissoudre ; pas à toi = refus ; sinon effet de rupture puis retrait.
#
# Appelée par : zy:seal/shatter
# Scores :
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.

execute unless entity @e[tag=zy.tgt,limit=1] run return run function zy:seal/dissolve
execute unless entity @e[tag=zy.tgt,tag=zy.owned,limit=1] run return run function zy:msg/not_mine
execute as @e[tag=zy.tgt,limit=1] at @s run function zy:seal/release
execute as @e[tag=zy.tgt,limit=1] run function zy:seal/clear
function zy:msg/shattered
scoreboard players add @s zy.sync 10
advancement grant @s only zy:zyon/shatter
