#> zy:seal/apply/momentum
#
# Pose le sceau momentum : tag de type zy.s<n>, cercle de balayage coloré, son et réglages propres à ce sceau.
# Notification n° 33 : « LIÉ ▸ ÉLAN »
#
# Appelée par : zy:seal/apply
# Scores :
#   zy.mom     1 quand un bonus d'Élan est appliqué au ZyoN.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

tag @s add zy.s3
tag @s add zy.fxp3
scoreboard players set #type zy.tmp 3
scoreboard players set @s zy.mom 1
function zy:fx/scan/momentum
particle minecraft:electric_spark ~ ~0.3 ~ 0.5 0.1 0.5 0.3 20 normal
particle minecraft:end_rod ~ ~0.1 ~ 0.3 0 0.3 0.02 6 normal
playsound zy:net.confirm player @a ~ ~ ~ 0.7 2
playsound zy:seal.place player @a ~ ~ ~ 0.5 1.7
playsound zy:ui.blip player @a ~ ~ ~ 0.5 1.4
scoreboard players set @a[tag=zy.cur,limit=1] zy.note 33
scoreboard players set @a[tag=zy.cur,limit=1] zy.msg 30
