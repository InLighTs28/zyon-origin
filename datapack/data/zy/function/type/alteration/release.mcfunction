#> zy:type/alteration/release
#
# Rupture au palier 7 : les effets néfastes du porteur éclatent sur tous les êtres à moins de 4 blocs (pas
# toi).
#
# Appelée par : zy:type/alteration/burst

# éclatement au palier 7 : les effets néfastes du porteur se répandent sur chaque être vivant à moins de 4 blocs (pas toi)
scoreboard players set #rel zy.tmp 1
scoreboard players set #amode zy.tmp 0
execute positioned ~ ~ ~ as @e[distance=..4,tag=!zy.cur,type=!#zy:inert] if data entity @s Health run tag @s add zy.arx
function zy:type/alteration/source
tag @e[tag=zy.arx] remove zy.arx
scoreboard players set #rel zy.tmp 0
particle dust{color:[0.38,0.86,0.38],scale:1.6} ~ ~1 ~ 2 0.5 2 0 60 normal
playsound zy:seal.shatter player @a ~ ~ ~ 1 0.9
