#> zy:multi/ct/new
#
# Nouveau jour Minecraft : tire le contrat du jour (type et objectif) pour tous les ZyoN.
#
# Appelée par : zy:admin/contract_new, zy:multi/global
# Scores :
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).

# un nouveau jour Minecraft : un nouveau contrat pour chaque ZyoN
scoreboard players operation #cday zy.ct = #day zy.ct
execute store result score #ctype zy.ct run random value 1..3
execute store result score #cn zy.ct run random value 2..3
execute store result score #cmin zy.ct run random value 4..8
execute if score #ctype zy.ct matches 1 run scoreboard players operation #cgoal zy.ct = #cmin zy.ct
execute if score #ctype zy.ct matches 1 run scoreboard players operation #cgoal zy.ct *= #60 zy.tmp
execute if score #ctype zy.ct matches 1 run scoreboard players set #crew zy.ct 1200
execute store result score #cflux zy.ct run random value 15..30
execute if score #ctype zy.ct matches 2 run scoreboard players operation #cgoal zy.ct = #cflux zy.ct
execute if score #ctype zy.ct matches 2 run scoreboard players operation #cgoal zy.ct *= #10 zy.tmp
execute if score #ctype zy.ct matches 2 run scoreboard players set #crew zy.ct 1500
execute if score #ctype zy.ct matches 3 run scoreboard players operation #cgoal zy.ct = #cn zy.ct
execute if score #ctype zy.ct matches 3 run scoreboard players set #crew zy.ct 1500
