#> zy:multi/global
#
# Multijoueur, une fois par seconde pour tout le serveur : appariement des partenaires de pacte, nouveau
# contrat à chaque nouveau jour Minecraft, boss de la Dérive.
#
# Appelée par : zy:global_second
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.tpt     réaction Ancre : ticks de protection après une téléportation détectée.
#   zy.rvt     réaction Révéler : secondes restantes de la révélation.

# ZyoN multijoueur, une fois par seconde (zy_multi.py)
function zy:multi/team/pairs
execute store result score #day zy.ct run time query day
execute unless score #day zy.ct = #cday zy.ct run function zy:multi/ct/new
scoreboard players remove @e[scores={zy.tpt=1..}] zy.tpt 1
tag @e[tag=zy.xtp,scores={zy.tpt=..0}] remove zy.xtp
scoreboard players remove @e[scores={zy.rvt=1..}] zy.rvt 1
tag @e[tag=zy.revd,scores={zy.rvt=..0}] remove zy.revd
execute if score #bcd zy.ct matches 1.. run scoreboard players remove #bcd zy.ct 1
execute if score #boss zy.ct matches 1 run function zy:multi/boss/second
