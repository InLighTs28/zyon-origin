#> zy:msg/locked_tier
#
# Notification « locked_tier » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis
# joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi
# » (un numéro) de l'affichage évite de répéter le texte partout.
# Notification n° 170 : « SCEAU VERROUILLÉ ▸ IL FAUT SON EMPREINTE »
#
# Appelée par : zy:seal/place_check
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# le sceau choisi demande son Empreinte
scoreboard players set @a[tag=zy.cur,limit=1] zy.note 170
scoreboard players set @a[tag=zy.cur,limit=1] zy.msg 50
execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.6
execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.5
