#> zy:prog/disc/s
#
# Découverte d'une structure : Résonance (#rw), Sync, notification.
# Notification n° 178 : « DÉCOUVERTE ▸ +800 RÉSONANCE »
#
# Appelée par : zy:prog/disc/r/s_ancient_city, zy:prog/disc/r/s_bastion, zy:prog/disc/r/s_desert_pyramid, zy:prog/disc/r/s_end_city, zy:prog/disc/r/s_fortress, zy:prog/disc/r/s_igloo, et 10 autres
# Scores :
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.disc    nombre de découvertes (biomes rares et structures).
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players operation @s zy.res += #rw zy.tmp
scoreboard players add @s zy.disc 1
scoreboard players add @s zy.sync 25
scoreboard players set @s zy.note 178
scoreboard players set @s zy.msg 60
playsound zy:net.confirm player @s ~ ~ ~ 0.8 1.3
function zy:prog/explore
