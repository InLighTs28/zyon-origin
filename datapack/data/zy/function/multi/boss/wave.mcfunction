#> zy:multi/boss/wave
#
# Vague : la Dérive vole un sceau à un ZyoN proche au hasard.
#
# Appelée par : zy:multi/boss/second
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).

scoreboard players set #bst zy.ct 0
execute at @e[type=minecraft:vex,tag=zy.dboss,limit=1] as @a[tag=zy.z,distance=..32,sort=random,limit=1] run function zy:multi/boss/steal
execute at @e[type=minecraft:vex,tag=zy.dboss,limit=1] run playsound zy:alert.drift hostile @a ~ ~ ~ 1.5 0.6
