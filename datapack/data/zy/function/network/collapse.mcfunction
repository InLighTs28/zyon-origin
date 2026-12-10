#> zy:network/collapse
#
# Effondrement : contrecoup, coût et effets.
#
# Appelée par : zy:network/dormant_tick, zy:seal/wear
# Scores :
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.

function zy:network/backlash
scoreboard players add @a[tag=zy.cur,limit=1] zy.cost 20
execute at @a[tag=zy.cur,limit=1] run particle minecraft:electric_spark ~ ~1 ~ 0.3 0.6 0.3 0.4 30 normal
execute at @a[tag=zy.cur,limit=1] run playsound zy:net.backlash player @a ~ ~ ~ 0.6 1.8
function zy:seal/clear
function zy:msg/backlash
advancement grant @a[tag=zy.cur,limit=1] only zy:zyon/collapse
