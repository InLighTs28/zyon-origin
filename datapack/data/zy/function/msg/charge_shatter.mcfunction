#> zy:msg/charge_shatter
#
# Notification « charge_shatter » : pose zy.note (QUEL texte afficher) et zy.msg (PENDANT combien de ticks),
# puis joue un son. Le texte lui-même est choisi par la barre du haut dans powers/hud/text.json : séparer le «
# quoi » (un numéro) de l'affichage évite de répéter le texte partout.
# Notification n° 52 : « RUPTURE CHARGÉE ▸ CLIC DROIT SUR UN PORTEUR »
#
# Appelée par : zy:input/charge_shatter
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @a[tag=zy.cur,limit=1] zy.note 52
scoreboard players set @a[tag=zy.cur,limit=1] zy.msg 40
execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.blip player @s ~ ~ ~ 0.6 0.9
