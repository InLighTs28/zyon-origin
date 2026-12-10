#> zy:multi/prof/save
#
# Enregistre les réglages du dernier porteur réglé dans le profil actif.
# Notification n° 164 : « PROFIL ENREGISTRÉ ▸ DOSAGES DU DERNIER PORTEUR »
#
# Appelée par : pouvoir menu, zy:cfg/run
# Scores :
#   zy.prof    profil d'Émetteur choisi (1 à 3, 0 = aucun).
#   zy.lpu     numéro (zy.uid) du porteur visé, pour savoir si la cible a changé.
#   zy.uid     numéro unique d'une entité visée. Le compteur global est le joueur factice #uid.
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

execute unless score @s zy.prof matches 1.. run return run function zy:multi/prof/msg_none
function zy:multi/prof/init
scoreboard players operation #sp zy.tmp = @s zy.prof
function zy:multi/prof/load
scoreboard players operation #su zy.tmp = @s zy.lpu
scoreboard players set #sv zy.tmp 0
execute as @e[tag=zy.m] if score @s zy.uid = #su zy.tmp run scoreboard players set #sv zy.tmp 1
execute if score #sv zy.tmp matches 0 run return run function zy:multi/prof/msg_noaim
execute as @e[tag=zy.m] if score @s zy.uid = #su zy.tmp run function zy:multi/prof/grab
function zy:multi/prof/store
scoreboard players set @s zy.note 164
scoreboard players set @s zy.msg 40
execute at @s run playsound zy:net.confirm player @s ~ ~ ~ 0.6 1.5
