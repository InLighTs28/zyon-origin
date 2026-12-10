#> zy:network/relay_check
#
# Accorde le progrès « Relais » quand un porteur relié est au-delà de la portée directe.
#
# Appelée par : zy:network/links

$execute if entity @e[tag=zy.live,tag=!zy.cur,distance=$(r)..] run advancement grant @s only zy:zyon/relay
