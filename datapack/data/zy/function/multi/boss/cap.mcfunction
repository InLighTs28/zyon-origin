#> zy:multi/boss/cap
#
# Retire du nombre de sceaux (zy.cap) les places volées par la Dérive, sans descendre sous 1.
#
# Exécutée en tant que le ZyoN, depuis core/stats.
#
# Appelée par : zy:core/stats
# Scores :
#   zy.cap     nombre maximal de sceaux actifs autorisé par le palier.
#   zy.stol    boss Dérive : sceaux volés par le boss à ce joueur.

# core/stats : places volées par la Dérive
scoreboard players operation @s zy.cap -= @s zy.stol
execute if score @s zy.cap matches ..0 run scoreboard players set @s zy.cap 1
