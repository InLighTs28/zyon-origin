#> zy:multi/prof/share
#
# Envoie le profil actif au partenaire de pacte.
# Notification n° 165 : « PROFIL ENVOYÉ À TON PARTENAIRE »
#
# Appelée par : pouvoir menu, zy:cfg/run
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).
#   zy.mate    zy.pid du partenaire de pacte.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

execute unless score @s zy.prof matches 1.. run return run function zy:multi/prof/msg_none
execute unless score @s zy.mate matches 1.. run return run function zy:multi/prof/msg_nomate
function zy:multi/prof/init
scoreboard players operation #sp zy.tmp = @s zy.prof
function zy:multi/prof/load
scoreboard players operation #mp zy.tmp = @s zy.mate
execute as @a[tag=zy.z] if score @s zy.pid = #mp zy.tmp run function zy:multi/prof/receive
scoreboard players set @s zy.note 165
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:net.confirm player @s ~ ~ ~ 0.6 1.5
