#> zy:core/tier_up
#
# Passage de palier : progrès, notification, sons et particules.
# Notification n° 44 : « RÉSONANCE ▸ PALIER 1 ATTEINT »
# Notification n° 45 : « RÉSONANCE ▸ PALIER 2 ATTEINT »
# Notification n° 46 : « RÉSONANCE ▸ PALIER 3 ATTEINT »
# Notification n° 47 : « RÉSONANCE ▸ PALIER 4 ATTEINT »
# Notification n° 48 : « RÉSONANCE ▸ PALIER 5 ATTEINT »
# Notification n° 49 : « RÉSONANCE ▸ PALIER 6 ATTEINT »
# Notification n° 50 : « RÉSONANCE ▸ PALIER 7 ATTEINT »
#
# Appelée par : zy:core/stats
# Scores :
#   zy.tierold palier de la seconde précédente : s'il diffère de zy.tier, on annonce la montée.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players operation @s zy.tierold = @s zy.tier
function zy:adv/tiers
execute if score @s zy.tier matches 1 run scoreboard players set @s zy.note 44
execute if score @s zy.tier matches 2 run scoreboard players set @s zy.note 45
execute if score @s zy.tier matches 3 run scoreboard players set @s zy.note 46
execute if score @s zy.tier matches 4 run scoreboard players set @s zy.note 47
execute if score @s zy.tier matches 5 run scoreboard players set @s zy.note 48
execute if score @s zy.tier matches 6 run scoreboard players set @s zy.note 49
execute if score @s zy.tier matches 7 run scoreboard players set @s zy.note 50
scoreboard players set @s zy.msg 60
playsound zy:net.up player @s ~ ~ ~ 1 1.4
playsound zy:net.surge player @s ~ ~ ~ 0.8 1.2
playsound zy:ui.blip player @s ~ ~ ~ 0.6 1
playsound zy:ui.blip player @s ~ ~ ~ 0.6 1.26
playsound zy:ui.blip player @s ~ ~ ~ 0.6 1.5
particle minecraft:end_rod ~ ~1 ~ 0.6 1 0.6 0.05 40
