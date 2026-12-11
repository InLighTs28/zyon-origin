#> zy:prog/print/weak6
#
# L'exploit de l'Empreinte n° 6 a été réussi sous le palier requis : rien n'est enregistré, notification «
# signal trop faible » une seule fois par palier (zy.pwt), puis 60 s sans nouvel essai (zy.pc6).
# Notification n° 185 : « SIGNAL TROP FAIBLE ▸ LA TRACE S'EFFACE »
#
# Appelée par : zy:prog/print/tr6
# Scores :
#   zy.pc6     Empreinte n° 6 (Transfusion) : secondes avant qu'une nouvelle trace puisse compter.
#   zy.tier    palier actuel, de 0 à 7. Il fixe le plafond de sceaux, la portée et la puissance.
#   zy.pwt     palier + 1 auquel le joueur a déjà été prévenu que son signal est trop faible pour une trace (0 = jamais).
#   zy.note    numéro de la dernière notification. Le texte est dans powers/hud/text.json et le fichier lang.
#   zy.msg     notification en cours, côté HUD : numéro du message affiché.

# l'exploit de la Transfusion a été réussi sous le palier de la prochaine Empreinte : rien d'enregistré (prévenu une fois par palier)
scoreboard players set @s zy.pc6 60
scoreboard players operation #pw zy.tmp = @s zy.tier
scoreboard players add #pw zy.tmp 1
execute if score @s zy.pwt = #pw zy.tmp run return 0
scoreboard players operation @s zy.pwt = #pw zy.tmp
scoreboard players set @s zy.note 185
scoreboard players set @s zy.msg 60
playsound zy:ui.blip player @s ~ ~ ~ 0.5 0.5
