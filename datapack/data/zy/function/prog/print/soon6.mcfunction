#> zy:prog/print/soon6
#
# L'exploit de l'Empreinte n° 6 pendant que le réseau « digère » la dernière trace (zy.pcg) : rien n'est
# enregistré, notification « le réseau écoute encore » une fois par trace (zy.pgw), puis 60 s sans nouvel
# essai.
# Notification n° 189 : « LE RÉSEAU ÉCOUTE ENCORE ▸ REVIENS PLUS TARD »
#
# Appelée par : zy:prog/print/tr6
# Scores :
#   zy.pcg     secondes de jeu avant qu'une nouvelle trace, de n'importe quelle Empreinte, puisse compter (3600 après chaque trace).
#   zy.pc6     Empreinte n° 6 (Transfusion) : secondes avant qu'une nouvelle trace puisse compter.
#   zy.pgw     1 si le joueur a déjà été prévenu que le réseau écoute encore (remis à 0 à chaque trace).
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# l'exploit de la Transfusion pendant que le réseau digère la dernière trace (zy.pcg) : rien d'enregistré (prévenu une fois)
scoreboard players set @s zy.pc6 60
execute if score @s zy.pgw matches 1 run return 0
scoreboard players set @s zy.pgw 1
scoreboard players set @s zy.note 189
scoreboard players set @s zy.msg 60
playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.8
