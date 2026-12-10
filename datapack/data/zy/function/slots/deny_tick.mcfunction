#> zy:slots/deny_tick
#
# Après 3 s, l'origine est retirée et l'écran de choix se rouvre (origin revoke puis origin gui).
#
# Appelée par : zy:tick
# Scores :
#   zy.dnt     ticks restants du message « plus de place ZyoN ».

# 3 s pour lire la plaque, puis l'origine est reprise et l'écran de choix se rouvre
scoreboard players remove @s zy.dnt 1
execute if score @s zy.dnt matches 1.. run return 0
tag @s remove zy.deny
origin revoke @s origins:origin
origin gui @s origins:origin
