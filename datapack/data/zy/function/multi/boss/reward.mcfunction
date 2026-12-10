#> zy:multi/boss/reward
#
# Récompense : un ZyoN gagne 600 de Résonance + 400 par sceau volé et +30 de Sync ; les autres joueurs, de
# l'expérience.
# Notification n° 152 : « LA DÉRIVE EST VAINCUE ▸ SCEAUX RÉCUPÉRÉS »
#
# Appelée par : zy:multi/boss/won
# Scores :
#   zy.stol    boss Dérive : sceaux volés par le boss à ce joueur.
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# ZyoN : 600 de Résonance + 400 par sceau qu'elle t'avait volé, Sync +30. Les autres : de l'expérience
execute unless entity @s[tag=zy.z] run return run xp add @s 200 points
scoreboard players set #k zy.tmp 400
scoreboard players operation #rw zy.tmp = @s zy.stol
scoreboard players operation #rw zy.tmp *= #k zy.tmp
scoreboard players add #rw zy.tmp 600
scoreboard players operation @s zy.res += #rw zy.tmp
scoreboard players add @s zy.sync 30
scoreboard players set @s zy.note 152
scoreboard players set @s zy.msg 60
playsound zy:ui.reward player @s ~ ~ ~ 1 0.9
