#> zy:multi/team/mate_bearer
#
# Message : c'est un porteur de ton partenaire, règle-le à l'Émetteur.
# Notification n° 121 : « PORTEUR DU PARTENAIRE ▸ RÈGLE-LE À L'ÉMETTEUR »
#
# Appelée par : zy:multi/team/interfere
# Scores :
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

scoreboard players set @a[tag=zy.cur,limit=1] zy.note 121
scoreboard players set @a[tag=zy.cur,limit=1] zy.msg 40
execute as @a[tag=zy.cur,limit=1] at @s run playsound zy:ui.select player @s ~ ~ ~ 0.5 1.4
return 0
