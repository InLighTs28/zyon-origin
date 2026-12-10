#> zy:multi/react/far
#
# Les porteurs d'Ancre marqués zy.far rejoignent le réseau à portée double. Fonction à macro : $(rx) vient du
# stockage zy:m r.
#
# Appelée par : zy:network/links

# Les porteurs d'Ancre marqués zy.far rejoignent le réseau à deux fois la portée
$execute as @e[tag=zy.owned,tag=zy.s7,tag=zy.far,tag=!zy.live] at @s if entity @e[tag=zy.live,distance=..$(rx)] run function zy:network/join
