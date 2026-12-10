#> zy:type/life/tick
#
# Sceau de Vie, à chaque tick : lit les PV des porteurs et répartit les blessures de tous ceux qui en ont
# pris, y compris un ZyoN isolé (zy.iso) : isolé = sens unique, il envoie ses blessures mais n'en reçoit
# jamais (type/life/spread l'exclut des receveurs). Un porteur qui reçoit sa part relit ses PV dans
# type/life/receive.
#
# Appelée par : zy:core/tick
# Scores :
#   zy.dmg     sur un porteur de Vie : PV perdus depuis la seconde précédente.

execute as @e[tag=zy.mine,tag=zy.s1] run function zy:type/life/read
execute as @e[tag=zy.mine,tag=zy.s1,scores={zy.dmg=1..}] at @s run function zy:type/life/spread
