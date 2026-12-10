#> zy:network/overload_start
#
# Début de la surcharge : 2 s de bourdonnement avant l'explosion.
#
# Appelée par : zy:network/overload_check
# Scores :
#   zy.over    1 quand le ZyoN est en surcharge (plus de sceaux que son plafond).

scoreboard players set @s zy.over 40
playsound zy:seal.charge player @a ~ ~ ~ 1.2 0.6
playsound zy:net.hum player @a ~ ~ ~ 1.5 2
function zy:msg/overload
