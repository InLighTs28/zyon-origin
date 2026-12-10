#> zy:msg/pulse
#
# Notification « pulse » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks), puis joue
# un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le « quoi »
# (un numéro) de l'affichage évite de répéter le texte partout.
# Notification n° 19 : « IMPULSION · TRANSFERTS 100 % · 5 S »
#
# Appelée par : zy:core/pulse_logic
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @a[tag=zy.cur,limit=1] zy.note 19
scoreboard players set @a[tag=zy.cur,limit=1] zy.msg 40
execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:net.surge player @s ~ ~ ~ 0.5 1.6
execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.5 2.0
