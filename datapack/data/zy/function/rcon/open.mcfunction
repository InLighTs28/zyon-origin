#> zy:rcon/open
#
# Ouvre la vue des liens (zy.con = 1), lue par link/aim.
#
# Appelée par : zy:rcon/hold
# Scores :
#   zy.con     1 quand la console (menu) est ouverte : la plaque de notification se cache.

# 3e touche maintenue : vue des liens (carte sous le réticule, voir link/aim)
scoreboard players set @s zy.con 1
playsound zy:console.open player @s ~ ~ ~ 0.5 1.2
