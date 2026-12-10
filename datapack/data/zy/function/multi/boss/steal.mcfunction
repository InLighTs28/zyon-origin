#> zy:multi/boss/steal
#
# Arrache un sceau au hasard au réseau du ZyoN (3 au plus) : une place de sceau en moins tant que la Dérive
# vit (zy.stol).
#
# Exécutée en tant que le ZyoN visé.
# Notification n° 151 : « LA DÉRIVE A VOLÉ UN SCEAU ▸ -1 PLACE JUSQU'À SA CHUTE »
#
# Appelée par : zy:multi/boss/spawn, zy:multi/boss/wave
# Scores :
#   zy.stol    boss Dérive : sceaux volés par le boss à ce joueur.
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.owner   sur un sceau : l'identifiant (zy.id) du ZyoN qui l'a posé. Sans propriétaire, le sceau est nettoyé.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# en tant que ZyoN : la Dérive arrache un sceau au hasard à ton réseau (3 au plus), −1 place tant qu'elle n'est pas vaincue
execute if score @s zy.stol matches 3.. run return 0
scoreboard players operation #sz zy.tmp = @s zy.id
tag @s add zy.stme
execute as @e[tag=zy.m,tag=!zy.stme] if score @s zy.owner = #sz zy.tmp run tag @s add zy.stc
tag @s remove zy.stme
tag @e[tag=zy.stc,sort=random,limit=1] add zy.stl
tag @e[tag=zy.stc] remove zy.stc
execute unless entity @e[tag=zy.stl,limit=1] run return 0
execute at @e[tag=zy.stl,limit=1] run particle minecraft:reverse_portal ~ ~1 ~ 0.4 0.8 0.4 0.3 60 normal
execute at @e[tag=zy.stl,limit=1] run playsound zy:net.down player @a ~ ~ ~ 1 0.5
execute as @e[tag=zy.stl] run function zy:seal/clear
tag @e[tag=zy.stl] remove zy.stl
scoreboard players add @s zy.stol 1
function zy:core/stats
scoreboard players set @s zy.note 151
scoreboard players set @s zy.msg 60
